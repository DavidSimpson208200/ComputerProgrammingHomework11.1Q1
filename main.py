try:
    a = open("time table.txt","r")
    print("file already existed, quiting")
    a.close()
except:
    a = open("time table.txt","x")
    a = open("time table.txt","a")
    a.write("TIME TABLES:")
    for i in range(1,13):
        a.write("\n---------------------------------------------------")
        a.write(f"\nthe {i} time tables:")
        for j in range(1,13):
            a.write(f"\n{i} X {j} = {i*j}")
    a.close()