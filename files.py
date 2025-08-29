def file_read_write():
    try:
    # 1.Ask the user for the file name
        input_file = input("Enter the filename to read: ").strip()
    
    # 2.try to open and read the file
        with open(input_file,"r") as f:
            content =f.read()

    # 3.Modify the content(example: make all text uppercase)
        modify_content = cotent.upper()

    # 4. write to a new file output-file
        output_file = "modified_" + input_file
          with open(output_file, "w") as f:
            f.write(modified_content)
            print(f"File successfully modified and saved as: {output_file}")

            except FileNotFoundError:
                print("Error: The file does not exist.")
            except PermissionError:
                print("Error: You don't have permission to read/write this file.")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

    # Run the program
        file_read_write()