import os

def bulk_file_renamer(folder_path,prefix,extension):

    try:
        file_list = os.listdir(folder_path)

        for index,file_name in enumerate(file_list):

            old_file_path = os.path.join(folder_path,file_name)

            new_file_name = f'{prefix}_{index+1}.{extension}'
            new_file_path = os.path.join(folder_path,new_file_name)

            os.rename(old_file_path,new_file_path)
            print(f'Renamed: {file_name} to {new_file_name}')

    except Exception as e:
        print(f'Error: {e}')

folder_path = 'C://Users//saqib//OneDrive//Pictures//Screenshots 1'
prefix = 'Screenshot'
extension = 'png'

bulk_file_renamer(folder_path,prefix,extension)