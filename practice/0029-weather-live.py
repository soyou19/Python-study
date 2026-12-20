"""第 29 课项目：北京未来三天的天气（联网版）。

数据来自 Open-Meteo，不需要 API key。运行：python 0029-weather-live.py
需要联网；具体的日期和气温会随运行当天变化。
"""

from urllib.parse import urlencode
from urllib.request import urlopen
import json

params = {
    'latitude': 39.9042,
    'longitude': 116.4074,
    'daily': 'weather_code,temperature_2m_max,temperature_2m_min',
    'timezone': 'Asia/Shanghai',
    'forecast_days': 3,
}
url = 'https://api.open-meteo.com/v1/forecast?' + urlencode(params)

with urlopen(url, timeout=15) as response:
    text = response.read().decode('utf-8')

data = json.loads(text)
daily = data['daily']
labels = ['今天', '明天', '后天']
print('北京未来三天：')
for i in range(3):
    print(labels[i], daily['time'][i],
          '最高', daily['temperature_2m_max'][i], '℃',
          '最低', daily['temperature_2m_min'][i], '℃')
