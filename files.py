import os 
import gzip

def list_files(directory):
    """
    List all files and directories in the specified directory.

    Args:
        directory (str): The path of the directory to list files from.

    Returns:
        list: A list of files and directories in the specified directory.
    """
    try:
        # Get the list of files and directories
        files_and_dirs = os.listdir(directory)
        return files_and_dirs
    except FileNotFoundError:
        print(f"The directory {directory} does not exist.")
        return []
    except PermissionError:
        print(f"Permission denied to access the directory {directory}.")
        return []
    except Exception as e:
        print(f"An error occurred while listing files in {directory}: {e}")
        return []

def read_file(file_path):
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print(f"The file {file_path} does not exist.")
        return ""
    except PermissionError:
        print(f"Permission denied to read the file {file_path}.")
        return ""
    except Exception as e:
        print(f"An error occurred while reading the file {file_path}: {e}")
        return ""

def write_file(file_path, content):
    try:
        with open(file_path, 'w') as file:
            file.write(content)
            print(f"Content written to {file_path}.")
    except PermissionError:
        print(f"Permission denied to write to the file {file_path}.")
    except Exception as e:
        print(f"An error occurred while writing to the file {file_path}: {e}")


def delete_file(file_path):
    try:
        os.remove(file_path)
        print(f"The file {file_path} has been deleted.")
    except FileNotFoundError:
        print(f"The file {file_path} does not exist.")
    except PermissionError:
        print(f"Permission denied to delete the file {file_path}.")
    except Exception as e:
        print(f"An error occurred while deleting the file {file_path}: {e}")

def create_directory(directory):
    try:
        os.makedirs(directory, exist_ok=True)
        print(f"The directory {directory} has been created.")
    except PermissionError:
        print(f"Permission denied to create the directory {directory}.")
    except Exception as e:
        print(f"An error occurred while creating the directory {directory}: {e}")

def delete_directory(directory):
    try:
        os.rmdir(directory)
        print(f"The directory {directory} has been deleted.")
    except FileNotFoundError:
        print(f"The directory {directory} does not exist.")
    except PermissionError:
        print(f"Permission denied to delete the directory {directory}.")
    except Exception as e:
        print(f"An error occurred while deleting the directory {directory}: {e}")

def rename_file(old_path, new_path):
    try:
        os.rename(old_path, new_path)
        print(f"The file {old_path} has been renamed to {new_path}.")
    except FileNotFoundError:
        print(f"The file {old_path} does not exist.")
    except PermissionError:
        print(f"Permission denied to rename the file {old_path}.")
    except Exception as e:
        print(f"An error occurred while renaming the file {old_path}: {e}")

def rename_directory(old_path, new_path):
    try:
        os.rename(old_path, new_path)
        print(f"The directory {old_path} has been renamed to {new_path}.")
    except FileNotFoundError:
        print(f"The directory {old_path} does not exist.")
    except PermissionError:
        print(f"Permission denied to rename the directory {old_path}.")
    except Exception as e:
        print(f"An error occurred while renaming the directory {old_path}: {e}")

def get_file_size(file_path):
    try:
        size = os.path.getsize(file_path)
        return size
    except FileNotFoundError:
        print(f"The file {file_path} does not exist.")
        return 0
    except PermissionError:
        print(f"Permission denied to access the file {file_path}.")
        return 0
    except Exception as e:
        print(f"An error occurred while getting the size of the file {file_path}: {e}")
        return 0  
def get_directory_size(directory):
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(directory):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                # Skip if it is a symbolic link
                if not os.path.islink(fp):
                    total_size += os.path.getsize(fp)
        return total_size
    except FileNotFoundError:
        print(f"The directory {directory} does not exist.")
        return 0
    except PermissionError:
        print(f"Permission denied to access the directory {directory}.")
        return 0
    except Exception as e:
        print(f"An error occurred while calculating the size of the directory {directory}: {e}")
        return 0

def move_file(source, destination):
    try:
        os.rename(source, destination)
        print(f"The file {source} has been moved to {destination}.")
    except FileNotFoundError:
        print(f"The file {source} does not exist.")
    except PermissionError:
        print(f"Permission denied to move the file {source}.")
    except Exception as e:
        print(f"An error occurred while moving the file {source}: {e}")

def move_directory(source, destination):
    try:
        os.rename(source, destination)
        print(f"The directory {source} has been moved to {destination}.")
    except FileNotFoundError:
        print(f"The directory {source} does not exist.")
    except PermissionError:
        print(f"Permission denied to move the directory {source}.")
    except Exception as e:
        print(f"An error occurred while moving the directory {source}: {e}")

def compress_file(file_path, output_path):

    try:
        with open(file_path, 'rb') as f_in:
            with gzip.open(output_path, 'wb') as f_out:
                f_out.writelines(f_in)
        print(f"The file {file_path} has been compressed to {output_path}.")
    except FileNotFoundError:
        print(f"The file {file_path} does not exist.")
    except PermissionError:
        print(f"Permission denied to compress the file {file_path}.")
    except Exception as e:
        print(f"An error occurred while compressing the file {file_path}: {e}")

def decompress_file(file_path, output_path):

    try:
        with gzip.open(file_path, 'rb') as f_in:
            with open(output_path, 'wb') as f_out:
                f_out.writelines(f_in)
        print(f"The file {file_path} has been decompressed to {output_path}.")
    except FileNotFoundError:
        print(f"The file {file_path} does not exist.")
    except PermissionError:
        print(f"Permission denied to decompress the file {file_path}.")
    except Exception as e:
        print(f"An error occurred while decompressing the file {file_path}: {e}")