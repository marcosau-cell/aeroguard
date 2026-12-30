import pandas as pd

data = {
    "engine_id": [1, 1, 1, 2, 2, 2, 3, 3],
    "cycle": [1, 2, 3, 1, 2, 3, 1, 2],
    "temperature": [518, 520, 525, 510, 512, 514, 530, 535]
}

df = pd.DataFrame(data)

print(df)