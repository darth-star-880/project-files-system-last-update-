#*******************************
#ideas for 
##################################

#downloads_path = os.path.expanduser("~/Downloads") find any downloads atomatic really great

 ###############################
#Python
# Map extensions to their destination folder names
#extension_folders = {
#    ".pdf": "pdf",
#    ".xlsx": "microsoft",
#    ".docx": "microsoft",
#    ".pptx": "microsoft",
#    ".zip": "winara files",
#    ".rar": "winara files",
#    ".jpg": "photos",
#    ".png": "photos",
#    ".py": "python projects",
#}

# Example file extension we are checking
#ext = ".pdf"

# Find which folder it belongs to instantly!
#folder_name = extension_folders.get(ext)


#if folder_name:
  #print(f"The extension {ext} belongs in the '{folder_name}' folder.")
  #yes1=os.path.join(makeitalist,folder_name)

  #shutil.move(yes,yes1)
#else:
  #print("Unknown file type, leave it alone.")



                ##########################

####import os
# import shutil

#destination_file = "C:\\Users\\pc\\Downloads\\pdf\\my_document.pdf"
#source_file = "C:\\Users\\pc\\Downloads\\my_document.pdf"

# Check if a file with that name already exists in the destination
###if os.path.exists(destination_file):
  ##print("A file with this name already exists! Let's rename it so we don't overwrite it.")

  # Split the name and extension to add '_copy'
  #base, ext = os.path.splitext(destination_file)
  #new_destination = base + "_copy" + ext

  #print(f"Moving to new safe name: {new_destination}")
  # shutil.move(source_file, new_destination)
##else:
  #print("Safe to move normally!")
  # shutil.move(source_file, destination_file)
 



 #****************************************************









#os.listdir(path='.')/os.stat(path)
import os
import shutil
import time
import socket
#os.makedirs(("D:\\downloadp\\ds\\pdf", exist_ok=True))
#os.path.join(filepath,x)
#name,ext=os.path.splitext(x)
print('this is going to slect download folder on your pc')
print('and organgze them plz wite')
print('plz wite for it to finsh ')
pc_name = socket.gethostname()# get id of pc
print(f"Computer Name: {pc_name}")
username = os.getlogin()#get log in name of pc really usiffl here
print(f"Logged-in User: {username}")
time.sleep(5)


makeitalist=os.path.expanduser("~/Downloads")
tothefiles=os.listdir(makeitalist)

os.makedirs(f"C:\\Users\\{username}\\Downloads\\pdf", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\microsoft", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\winara files", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\web pages", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\internt things", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\photos", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\python projects", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\mp3", exist_ok=True)
os.makedirs(f"C:\\Users\\{username}\\Downloads\\niggars", exist_ok=True)

for x in tothefiles:
	yes=os.path.join(makeitalist,x)
	chek=os.stat(yes)
	name,ext=os.path.splitext(x)
	
	print(f'the file name :{x}---->size:{chek.st_size}')

	

	x1=['.zip','.win','.pdf',".html",'.exe','.xlsx','.pptx',".docx",'.jpg','.msix','.png','.rar','.py','.mp3','.mp4','.jfif','.jpeg',".webp",'.gif']
	if ext == '.pdf' :
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\pdf")
	elif ext == '.xlsx'or ext =='.pptx'or ext ==".docx":
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\microsoft")
	elif ext =='.zip'or ext =='.win'or ext == ".rar":
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\winara files")
	elif ext == '.html':
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\web pages")
	elif ext == '.exe' or ext == '.msix' :
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\internt things")
	elif ext == '.jpg'or ext == '.png' or ext == '.jfif' or ext =='.jpeg' or ext ==".webp"or ext =='.gif':
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\photos")
	elif ext == '.py':
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\python projects")
	elif ext == '.mp3':
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\mp3")
	elif ext == '.mp4':
		shutil.move(yes,f"C:\\Users\\{username}\\Downloads\\niggars")

	
	

