
import argparse
import os

def extract_bios(cap_file_path):
    """
    Extracts the BIOS binary from an ASUS .CAP file by skipping the 2048-byte header.

    Args:
        cap_file_path (str): The path to the input .CAP file.

    Returns:
        str: The path to the created .bin file.
    """
    header_size = 2048  # Standard header size for ASUS .CAP files

    # Check if the file exists
    if not os.path.exists(cap_file_path):
        raise FileNotFoundError(f"Error: The file '{cap_file_path}' was not found.")

    # Check file size
    if os.path.getsize(cap_file_path) <= header_size:
        raise ValueError(f"Error: The file '{cap_file_path}' is smaller than the expected header size.")

    # Define the output file path
    output_filename = os.path.splitext(os.path.basename(cap_file_path))[0] + ".bin"
    output_filepath = os.path.join(os.path.dirname(cap_file_path), output_filename)

    try:
        with open(cap_file_path, 'rb') as cap_file:
            # Skip the header
            cap_file.seek(header_size)
            # Read the rest of the file
            bios_data = cap_file.read()

        with open(output_filepath, 'wb') as bin_file:
            # Write the data to the new .bin file
            bin_file.write(bios_data)

        print(f"Successfully extracted BIOS to: {output_filepath}")
        return output_filepath

    except IOError as e:
        raise IOError(f"An error occurred while reading or writing files: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Extracts the raw BIOS binary from an ASUS .CAP firmware file."
    )
    parser.add_argument(
        "cap_file",
        metavar="BIOS.CAP",
        type=str,
        help="Path to the input ASUS .CAP file."
    )

    args = parser.parse_args()

    try:
        extract_bios(args.cap_file)
    except (FileNotFoundError, ValueError, IOError) as e:
        print(e)
        exit(1)
