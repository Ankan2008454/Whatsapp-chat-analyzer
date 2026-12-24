import pandas as pd
import re

def preprocess(data):
    pattern = r'^\[(\d{1,2}/\d{1,2}/\d{2}),\s*(\d{1,2}:\d{2}:\d{2}\s*[AP]M)\]\s*([^\n:]+):\s*([^\n]*)'
    messages = re.findall(pattern, data, re.MULTILINE)

    df = pd.DataFrame(
        messages,
        columns=['Date', 'Time', 'Sender', 'Message']
    )

    df['DateTime'] = pd.to_datetime(
        df['Date'].str.strip() + ' ' + df['Time'].str.strip(),
        format='%m/%d/%y %I:%M:%S %p'
    )

    return df