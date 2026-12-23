# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt
import random
import shutil
import tempfile

# First drop the `external_data` directory if it exists, to ensure
# a clean environment for the demo
pxt.drop_dir('external_data', force=True)
pxt.create_dir('external_data')


# %%NBQA-CELL-SEPe2a9c4
v = pxt.create_table('external_data/videos', {'video': pxt.Video})

prefix = 's3://multimedia-commons/'
paths = [
    'data/videos/mp4/ffe/ffb/ffeffbef41bbc269810b2a1a888de.mp4',
    'data/videos/mp4/ffe/feb/ffefebb41485539f964760e6115fbc44.mp4',
    'data/videos/mp4/ffe/f73/ffef7384d698b5f70d411c696247169.mp4',
]
v.insert({'video': prefix + p} for p in paths)


# %%NBQA-CELL-SEPe2a9c4
rows = list(v.select(v.video).collect())
rows[0]


# %%NBQA-CELL-SEPe2a9c4
local_path = tempfile.mktemp(suffix='.mp4')
shutil.copyfile(rows[0]['video'], local_path)
local_path


# %%NBQA-CELL-SEPe2a9c4
v.insert([{'video': local_path}])


# %%NBQA-CELL-SEPe2a9c4
rows = list(v.select(v.video).collect())
rows


# %%NBQA-CELL-SEPe2a9c4
@pxt.udf
def f(v: pxt.Video) -> int:
    print(f'{type(v)}: {v}')
    return 1


# %%NBQA-CELL-SEPe2a9c4
v.select(f(v.video)).show()


# %%NBQA-CELL-SEPe2a9c4
v.insert([{'video': prefix + 'bad_path.mp4'}])


# %%NBQA-CELL-SEPe2a9c4
# create invalid .mp4
with tempfile.NamedTemporaryFile(
    mode='wb', suffix='.mp4', delete=False
) as temp_file:
    temp_file.write(random.randbytes(1024))
    corrupted_path = temp_file.name

v.insert([{'video': corrupted_path}])


# %%NBQA-CELL-SEPe2a9c4
v.insert(
    [{'video': prefix + 'bad_path.mp4'}, {'video': corrupted_path}],
    on_error='ignore',
)


# %%NBQA-CELL-SEPe2a9c4
v.select(v.video == None, v.video.errortype, v.video.errormsg).collect()


# %%NBQA-CELL-SEPe2a9c4
v.where(v.video.errortype != None).select(v.video.errormsg).collect()


# %%NBQA-CELL-SEPe2a9c4
v.select(v.video.fileurl, v.video.localpath).collect()
