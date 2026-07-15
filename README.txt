comp 3010 a1
Student: Joseph Plett - 7907588

contains part 1 webserver
webserver.py
run with command: python3 webserver.py portnum folder -m 
    where portnum is the port you want the server on
    folder is the folder you want to pull data from (can not be a path as '/' gets removed so you could do folder = myfolder/ and it will still work)
    -m is optional and it enables the server to run with multithreading 

contains part 2 anylasis 
pyton_client.py
testrunner.py
experiment-results.md 
some image files
    must manialy change the host in python_client.py to point to whatever bird machine the server is running on, and run testrunner.py to actually run a test.

contains part 3 scraper test
scraper.c
build with command: gcc -o scraper scraper.c
then run with: ./scraper