Explanation about the [alu\_regex-data-extraction-cmenankiti](https://github.com/cmenankiti/alu_regex-data-extraction-cmenankiti)  
 Directory

Firstly, you will need to git clone the directory into your local terminal or any OS-based terminal. The terminal it is cloned in should have python3 installed in it.

After the directory has been successfully cloned, I would advise we open the sample\_input.txt file to view the raw data (which contains the contents that will be matched and the contents that won’t be matched).

Next, you would then run the source\_code.py file. This file contains the python code for the regular expression, validation and creation and overwriting of the output.json file. To run the source\_code.py file run the command below:

python3 source\_code.py

After it is run it will display the matched data and create/overwrite the output.json file. To view the contents in the json file, run the command below:

cat output.json

You could also choose to overwrite the sample\_input file to test how well the python file runs. 
