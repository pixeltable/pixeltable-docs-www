# %%NBQA-CELL-SEPe2a9c4
import os

os.environ['PIXELTABLE_TIME_ZONE'] = 'America/Los_Angeles'


# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.drop_dir('tz_demo', force=True)
pxt.create_dir('tz_demo')
t = pxt.create_table(
    'tz_demo/example', {'dt': pxt.Timestamp, 'note': pxt.String}
)


# %%NBQA-CELL-SEPe2a9c4
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

naive_dt = datetime(2024, 8, 9, 23, 0, 0)
explicit_dt = datetime(
    2024, 8, 9, 23, 0, 0, tzinfo=ZoneInfo('America/Los_Angeles')
)
other_dt = datetime(
    2024, 8, 9, 23, 0, 0, tzinfo=ZoneInfo('America/New_York')
)

t.insert(
    [
        {'dt': naive_dt, 'note': 'No time zone specified (uses default)'},
        {
            'dt': explicit_dt,
            'note': 'Time zone America/Los_Angeles was specified explicitly',
        },
        {
            'dt': other_dt,
            'note': 'Time zone America/New_York was specified explicitly',
        },
    ]
)


# %%NBQA-CELL-SEPe2a9c4
t.collect()


# %%NBQA-CELL-SEPe2a9c4
t.select(
    t.dt, dt_new_york=t.dt.astimezone('America/New_York'), note=t.note
).collect()


# %%NBQA-CELL-SEPe2a9c4
t.select(
    t.dt,
    day_default=t.dt.day,
    day_eastern=t.dt.astimezone('America/New_York').day,
).collect()
