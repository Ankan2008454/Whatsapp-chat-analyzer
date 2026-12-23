import pandas as pd
import re
def preprocess(data):
    pattern=r'\[(.*?),(.*?)](.*?):(.*)'
    messages=re.findall(pattern,data)
    df=pd.DataFrame(messages, columns=['Date', 'Time', 'Sender', 'Message'])
    df['DateTime'] = pd.to_datetime(
        df['Date'] + ' ' + df['Time'],
        format='%m/%d/%y %I:%M:%S %p'
    )
    return df