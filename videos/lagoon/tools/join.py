"""Grades every picture and joins them with the sound.  python join.py FRAMES_DIR SOUND.wav OUT.mp4 WIDTH FPS STEP"""
import sys, os, subprocess, glob; from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cv2; from grade import grade, read
D, SND, OUT, W, FPS, STEP = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], int(sys.argv[6])
def one(i): cv2.setNumThreads(1); return grade(read(f"{D}/f{i:04d}.exr"), i, W)
if __name__ == "__main__":
    ids = list(range(0, 192, STEP)); h, w = one(0).shape[:2]
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", FPS, "-i", "-", "-i", SND, "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", "8", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for im in pool.imap(one, ids): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
