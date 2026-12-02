import sys
from pathlib import Path
import ffmpeg


def split_video(input_file: str, split_length_minutes: int = 30):
    input_path = Path(input_file)
    
    # Check if the file actually exists
    if not input_path.exists():
        print(f"Error: File '{input_file}' not found.")
        print("Make sure you typed the name correctly or provided the full path.")
        return

    # 1. Create a dedicated output folder named after the video
    output_folder = input_path.parent / f"{input_path.stem}_splits"
    output_folder.mkdir(exist_ok=True)
    print(f"Output folder: {output_folder}")

    # 2. Get the total duration of the video in seconds
    try:
        probe = ffmpeg.probe(str(input_path))
        duration = float(probe["format"]["duration"])
    except ffmpeg.Error as e:
        print(f"Error reading video metadata: {e.stderr.decode() if e.stderr else e}")
        return

    total_minutes = duration / 60
    print(f"Total video duration: {total_minutes:.2f} minutes")

    # 3. Calculate split settings
    split_length_seconds = split_length_minutes * 60
    current_start = 0
    part_number = 1

    # 4. Split the video into chunks
    while current_start < duration:
        output_filename = f"{input_path.stem}_part{part_number:02d}{input_path.suffix}"
        output_path = output_folder / output_filename

        print(f"Creating {output_path.name}...")

        try:
            # vcodec='copy' and acodec='copy' ensure zero quality loss
            (
                ffmpeg.input(str(input_path), ss=current_start)
                .output(
                    str(output_path),
                    t=split_length_seconds,
                    vcodec="copy",
                    acodec="copy",
                )
                .overwrite_output()
                .run(capture_stdout=True, capture_stderr=True)
            )
        except ffmpeg.Error as e:
            print(f"Error processing part {part_number}: {e.stderr.decode() if e.stderr else e}")
            return

        current_start += split_length_seconds
        part_number += 1

    print(f"Success! All parts saved in: {output_folder}")


if __name__ == "__main__":
    # Check if a filename was provided in the command line
    if len(sys.argv) < 2:
        print("Error: No video file specified.")
        print("Usage: python sp.py \"your_video_name.webm\"")
        sys.exit(1)
        
    # Grab the filename passed from CMD
    video_to_split = sys.argv[1]
    split_video(video_to_split)
