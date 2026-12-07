import cv2
import numpy as np
import mediapipe as mp
import pyaudio
import threading
import time

# ---------- Config ----------
MASK_PATH = "C:/image.png" # Change if using a different path
CAM_INDEX = 0 # 0 = primary webcam
AUDIO_RATE = 44100 # Audio sampling rate
CHUNK = 1024 # Audio buffer size
PITCH_SHIFT = -2 # Pitch shift in semitones (negative for deeper voice)

# Puntos de la malla de MediaPipe que usaremos
IDX_RIGHT_EYE = 33
IDX_LEFT_EYE = 263
IDX_CHIN = 152

# Contorno "face oval" para recortar solo el rostro
FACE_OVAL_IDX = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365,
         379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93,
         234, 127, 162, 21, 54, 103, 67, 109]

# ---------- Carga de máscara ----------

mask_rgba = cv2.imread(MASK_PATH, cv2.IMREAD_UNCHANGED)
if mask_rgba is None:
  raise FileNotFoundError(f"No pude cargar la máscara en: {MASK_PATH}")

# Asegurar canal alfa
if mask_rgba.shape[2] == 3:
  alpha = np.full(mask_rgba.shape[:2], 255, dtype=np.uint8)
  mask_rgba = np.dstack([mask_rgba, alpha])

h_m, w_m = mask_rgba.shape[:2]
mask_pts = np.float32([
  (0.30 * w_m, 0.40 * h_m), # ojo derecho
  (0.70 * w_m, 0.40 * h_m), # ojo izquierdo
  (0.50 * w_m, 0.93 * h_m) # mentón
])


# ---------- MediaPipe ----------
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
  static_image_mode=False,
  refine_landmarks=True,
  max_num_faces=1,
  min_detection_confidence=0.6,
  min_tracking_confidence=0.6
)


cap = cv2.VideoCapture(CAM_INDEX)
if not cap.isOpened():
  raise RuntimeError("No pude abrir la cámara. Cambia CAM_INDEX si tienes varias cámaras.")

# ---------- Audio Setup ----------
p = pyaudio.PyAudio()
stream_in = p.open(format=pyaudio.paFloat32, channels=1, rate=AUDIO_RATE, input=True, frames_per_buffer=CHUNK)
stream_out = p.open(format=pyaudio.paFloat32, channels=1, rate=AUDIO_RATE, output=True, frames_per_buffer=CHUNK)

# Pitch shifting function
def pitch_shift(audio, semitones, rate=AUDIO_RATE):
  # Convert audio to frequency domain
  n = len(audio)
  fft = np.fft.fft(audio)
  freq = np.fft.fftfreq(n, 1/rate)
  
  # Shift frequencies
  shift = 2 ** (semitones / 12.0)
  new_fft = np.zeros_like(fft)
  new_n = int(n / shift)
  for i in range(n//2):
    new_idx = int(i * shift)
    if new_idx < n//2:
      new_fft[new_idx] = fft[i]
      new_fft[-new_idx] = fft[-i]
  
  # Convert back to time domain
  shifted = np.fft.ifft(new_fft).real
  return shifted.astype(np.float32)

# Audio processing thread
def audio_processing():
  while True:
    try:
      # Read audio chunk
      data = stream_in.read(CHUNK, exception_on_overflow=False)
      audio = np.frombuffer(data, dtype=np.float32)

      # Apply pitch shift
      shifted_audio = pitch_shift(audio, PITCH_SHIFT)
      
      # Write to output
      stream_out.write(shifted_audio.tobytes())

    except Exception as e:
      print(f"Error en audio: {e}")
      break

# Start audio thread
audio_thread = threading.Thread(target=audio_processing, daemon=True)
audio_thread.start()

# ---------- Video Processing Functions ----------
def landmarks_to_points(landmarks, w, h, idxs):
  pts = []
  for i in idxs:
    lm = landmarks[i]
    pts.append((int(lm.x * w), int(lm.y * h)))
  return np.array(pts, dtype=np.int32)

def keep_only_face(frame, face_pts):
  face_mask = np.zeros(frame.shape[:2], dtype=np.uint8)
  cv2.fillConvexPoly(face_mask, face_pts, 255)
  face_only = cv2.bitwise_and(frame, frame, mask=face_mask)
  bg_black = np.zeros_like(frame)
  bg_black = cv2.bitwise_and(bg_black, bg_black, mask=255 - face_mask)
  return face_only + bg_black, face_mask

def overlay_affine(base_bgr, overlay_rgba, src_pts, dst_pts):
  H, W = base_bgr.shape[:2]
  M = cv2.getAffineTransform(src_pts, dst_pts.astype(np.float32))
  warped = cv2.warpAffine(overlay_rgba, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_TRANSPARENT)
  warped_bgr = warped[..., :3]
  warped_alpha = warped[..., 3]
  inv_alpha = cv2.bitwise_not(warped_alpha)
  bg_part = cv2.bitwise_and(base_bgr, base_bgr, mask=inv_alpha)
  fg_part = cv2.bitwise_and(warped_bgr, warped_bgr, mask=warped_alpha)
  return cv2.add(bg_part, fg_part)

# ---------- Main Loop ----------
print("Presiona 'q' para salir.")
while True:
  ret, frame = cap.read()
  if not ret:
    break

  frame = cv2.flip(frame, 1)
  h, w = frame.shape[:2]
  rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
  res = face_mesh.process(rgb)
  out = np.zeros_like(frame)

  if res.multi_face_landmarks:
    lms = res.multi_face_landmarks[0].landmark
    (rx, ry) = (int(lms[IDX_RIGHT_EYE].x * w), int(lms[IDX_RIGHT_EYE].y * h))
    (lx, ly) = (int(lms[IDX_LEFT_EYE].x * w), int(lms[IDX_LEFT_EYE].y * h))
    (cx, cy) = (int(lms[IDX_CHIN].x * w), int(lms[IDX_CHIN].y * h))
    face_pts_affine = np.float32([(rx, ry), (lx, ly), (cx, cy)])
    face_oval_pts = landmarks_to_points(lms, w, h, FACE_OVAL_IDX)
    face_only, face_mask = keep_only_face(frame, face_oval_pts)
    out = overlay_affine(face_only, mask_rgba, mask_pts, face_pts_affine)
    out = cv2.bitwise_and(out, out, mask=face_mask)

  cv2.imshow("Cara con máscara (fondo negro)", out)

  if cv2.waitKey(1) & 0xFF == ord('q'):
    break

# ---------- Cleanup ----------
cap.release()
stream_in.stop_stream()
stream_in.close()
stream_out.stop_stream()
stream_out.close()
p.terminate()
cv2.destroyAllWindows()
