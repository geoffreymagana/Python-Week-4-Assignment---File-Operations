def modify_file_content(content):
    # Modify the content (for example, convert to uppercase)
    return content.upper()

def process_file():
    while True:
        # Get input filename from user
        input_filename = input("Enter the name of the file you want to modify.\nInclude the file extension: ")
        
        try:
            # Try to open and read the input file
            with open(input_filename, 'r') as input_file:
                content = input_file.read()
                
            # Modify the content
            modified_content = modify_file_content(content)
            
            # Create output filename by adding '_modified' before the extension
            output_filename = input_filename.rsplit('.', 1)
            output_filename = f"{output_filename[0]}_modified.{output_filename[1]}"
            
            # Write modified content to new file
            with open(output_filename, 'w') as output_file:
                output_file.write(modified_content)
                
            print(f"\nSuccess! Modified content has been written to {output_filename}")
            break
            
        except FileNotFoundError:
            print(f"\nError: The file '{input_filename}' was not found.")
            retry = input("Would you like to try another file? (yes/no): ")
            if retry.lower() != 'yes':
                break
                
        except PermissionError:
            print(f"\nError: Permission denied to access '{input_filename}'.")
            retry = input("Would you like to try another file? (yes/no): ")
            if retry.lower() != 'yes':
                break
                
        except Exception as e:
            print(f"\nAn unexpected error occurred: {str(e)}")
            retry = input("Would you like to try another file? (yes/no): ")
            if retry.lower() != 'yes':
                break

if __name__ == "__main__":
    print("Welcome to File Modifier Program!")
    print("This program will read a file, modify its content, and save it to a new file.")
    print("=" * 100)
    
    process_file()
