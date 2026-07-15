# multi vs singal thread resutls
## test one
### Method
I ran 100 requests for a jpeg to my server using multithreading, then did that 1000 times for both the multithreaded and single threaded version.
The webserver was run off aviary while I made the requests using my home computer and turning of the UM vpn.
The code i used to do this can be found in my assignment hand in labeled python_client.py.
### boxplots
![Alt text](singleChart.png)![Alt text](image-1.png)
### anyalisis
To be completely candid i think it likely my experiment failed. My test only took a couple of minutes per server type apon doing further testing i discovered that doing 100 requests to a single thread server took me 9.625248432159424. i have now altered my code and the test is taking a really long time. with somes sets under 2 seconds and others over 60, makes me wonder if other students are craming the project and its effecting my results 
## test two
### Method 
I ran the same quantity of tests but this time used testrunner.py to run my python_client.py this recorded the actual time to recieve the requests rather then how quickly my computer could make them
### boxplots
![Alt text](<chart (3).png>)![Alt text](<chart (4).png>)
### final anyalisis 
test 2 worked a lot better and got me the actual info i needed, there was an issue that occured while running the multithreaded version that effected some of the data causing that huge spike makeing my boxplots very hard to read. looing at data multi threading did have a speed increase but unfotunetly cause the error that occured im hesatent to say anything dafinative 