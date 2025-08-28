import fontforge, re, os

pathRel = input(">>>>> Please provide the name of the directory in ~/Desktop/fonts which you would like to clean: ")

desktopPath = "/Users/[USERNAME]/Desktop"; # to change to user's path
processedDirPath = desktopPath + "/processed-fonts/" + pathRel
ext = (".otf", ".ttf")
srcFolder = desktopPath + "/fonts/" + pathRel

failedFiles = []
failedFilesLog = []
cleanedFontsLog = []
cleanedFonts = []
cleanedFontsLogFiles = []

def fontCleaning(file) : 
    try :
        font = fontforge.open(srcFolder + "/" + file)
        print(f'>>>>>>{font}')
        
        file_extension = (os.path.splitext(file))[1]
        print(file_extension)
        
        if file_extension.lower() not in ext :
            failedFiles.append(file)
            failedFilesLog.append([file, 'Bad File Type'])

        sfnt_names = font.sfnt_names;
        for name in sfnt_names :
            font.appendSFNTName(name[0], name[1], '')
        font.fontname = re.sub("[^a-zA-Z0-9]", "", font.fontname)

        try:
            font.familyname = re.sub("[^a-zA-Z0-9]", "", font.familyname)
        except:
            font.familyname = font.fontname

        try:
            font.fullname = re.sub("[^a-zA-Z0-9]", "", font.fullname)
        except:
            font.fullname = font.fontname

        # Remove sfntRevision, version, and weight
        font.sfntRevision = None;
        font.weight = ""
        font.version = ""

        # Font File Name Clean
        fontFileName = re.sub("[^a-zA-Z0-9.]", "", file)
        
        #Output gathering
        cleanedFonts.append(fontFileName)
        cleanedFontsLog.append([("fontname",font.fontname), ("familyname", font.familyname), ("fullname",font.fullname), ("sfntRevision",font.sfntRevision), ("weight", font.weight), ("version",font.version) ]) #append a list so the final log will be a nested list

         # Save the font to local directory - fontFileName does not have to be file
        font.generate(processedDirPath + "/" + fontFileName);
    except OSError :
        failedFilesLog.append([file, str(OSError)])
        failedFiles.append(file)

def outputPod (list, type) :
    if type == "failed" :
        if list[0][0] == '.DS_Store' :
            list.pop(0)
        if len(failedFiles) > 0 :   
            for x in range(len(failedFiles)-1) :
                print(f'>{list[x][0]}')
            print(failedFilesLog)
    elif type == "clean" :
        for font in list :
            print(f">> {list.index(font)+1}")
            print(f'>> {font[0][1]} :')
            for spec in range(len(font)) :
                print(f">> |- {font[spec][0].title()} > {font[spec][1]}")
            print(f">>")

def userExperience() :
    print(f"Number of fonts: {len(cleanedFonts)}")
    print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print(f">> Cleaned Fonts Log --- {len(cleanedFonts)} ")
    print(outputPod(cleanedFontsLog, 'clean'))
    print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print(" ")
    if len(failedFilesLog) > 0 :
        print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
        print(f">> Failed Files Log --- {len(failedFiles)}")
        print(outputPod(failedFilesLog, 'failed'))
        print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
        print(" ")
    print(cleanedFonts)

def cleanLoop(dir) : 
    path = os.listdir(dir)
    print(path)
    if not os.path.exists(processedDirPath) :
        os.mkdir(desktopPath + "/processed-fonts/" + pathRel)
    for file in path :
        print(f">> File from OS --- {file}")
        fontCleaning(file)

cleanLoop(srcFolder)
userExperience()
