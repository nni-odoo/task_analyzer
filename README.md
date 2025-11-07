## Installation Instruction:

1. Install ollama on your local machine by following the instructions [here](https://ollama.com/download).
2. Run `ollama pull deepseek-r1:1.5b` to download the model. (in the future, we might consider using another model)
3. Please create an API Key for your Odoo account by following the instruction [here](https://www.odoo.com/documentation/18.0/developer/reference/external_api.html#api-keys). *PLEASE STORE THE API KEY TEMPORARILY SOMEWHERE AS ODOO WILL NO SHARE IT TO YOU AGAIN ONCE YOU CLOSED THE WINDOW"
4. Install dependency with `pip3 install -r requirements.txt`
5. Run `python config.py` to create a `.env` file with your Odoo credentials. This credential is secured only in your computer.
6. Run `python main.py`


## Task:
The main focus of this is to build a good prompt that can process the data fetched from Odoo and generate meaningful insights.
Refer to the file: `prompt1.txt`.
The part that needs to be changed is the section after "the data is as folows:"
