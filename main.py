import curses

from numpy import std
from db_utils import fetch_table_data, insertRow, deleteRow, countRows, dataTables
from analysis_utils import iqrAnalysis, analyzeTables, maxVal, minVal, meanVal
from serial_utils import getTelem

anomalies = iqrAnalysis('heartRate', 'value', 1)

def write(ui, string, y, x, width):
    ui.addstr(y, x, " " * width)
    ui.addstr(y, x, string) 



def main(stdscr):
    # Clear screen
    stdscr.clear()
    
    stdscr.refresh()

    while True:        
        height, width = stdscr.getmaxyx()
        
        # ---UI Entries start---
        anomalies = analyzeTables(10)
       
        #Anomaly alert
        if anomalies[0]:
            write(stdscr, "POSSIBLE HID DETECTED", 0, 0, width)
        else:
            write(stdscr, "Patient is nominal", 0, 0, width)

        write(stdscr, "Packet Stream: " + str(getTelem('/dev/ttyACM0', 5)), 1, 0, width)

        write(stdscr, "Number of Entries: " + str(countRows()), 2, 0, width)
        
        write(stdscr, "Total Number of Anomalies: " + str(anomalies[1]), 3, 0, width)
        
        write(stdscr, 
                    "Maximum Value: " + 
                    str(maxVal(dataTables[0])) + " " + 
                    str(maxVal(dataTables[1])) + " " + 
                    str(maxVal(dataTables[2])) + " " + 
                    str(maxVal(dataTables[3])) + " " + 
                    str(maxVal(dataTables[4])) + " " 
                    , 4, 0, width)
        
        write(stdscr, 
                    "Minimum Value: " + 
                    str(minVal(dataTables[0])) + " " + 
                    str(minVal(dataTables[1])) + " " + 
                    str(minVal(dataTables[2])) + " " + 
                    str(minVal(dataTables[3])) + " " + 
                    str(minVal(dataTables[4])) + " " 
                    , 5, 0, width)
        
        write(stdscr, 
                    "Mean Value: " + 
                    str(meanVal(dataTables[0])) + " " + 
                    str(meanVal(dataTables[1])) + " " + 
                    str(meanVal(dataTables[2])) + " " + 
                    str(meanVal(dataTables[3])) + " " + 
                    str(meanVal(dataTables[4])) + " " 
                    , 6, 0, width)
        # ---UI Entries end---

        insertRow(getTelem('/dev/ttyACM0', 5))
        
        if countRows() > 1000:
            deleteRow()

        stdscr.refresh()

curses.wrapper(main)


