if __name__ == '__main__':
    if sys.argv[1] == 'cues': cues(); print('cues ok'); sys.exit()
    if sys.argv[1] == 'stills':
        import os; os.makedirs('review', exist_ok=True)
        for tt in [float(x) for x in sys.argv[2].split(',')]: cv2.imwrite(f'review/s{tt:05.2f}.jpg', frame(tt))
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', P + 'data/mix.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                          '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-shortest', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait(); print('done')
