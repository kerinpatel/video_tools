import os
import subprocess
import sys


def fast_trim(input_path, output_path, start_time, end_time):
  command = [
      "ffmpeg",
      "-ss",
      start_time,
      "-to",
      end_time,
      "-i",
      input_path,
      "-c",
      "copy",
      output_path,
  ]
  subprocess.run(command, check=True)


# Check if a filename was provided in the command line
if len(sys.argv) < 2:
  print('Usage: python tri.py "<video_filename>"')
  sys.exit(1)

input_file = sys.argv[1]

# Automatically create output name keeping the same file extension (.webm)
base_name, ext = os.path.splitext(input_file)
output_file = f"{base_name}_cut{ext}"

start = input("Enter start time (HH:MM:SS): ")
end = input("Enter end time (HH:MM:SS): ")

fast_trim(input_file, output_file, start, end)
print(f"Saved to: {output_file}")
