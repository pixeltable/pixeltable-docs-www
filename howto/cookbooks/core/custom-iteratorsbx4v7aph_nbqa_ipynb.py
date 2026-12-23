# %%NBQA-CELL-SEPe2a9c4
import pixeltable as pxt

pxt.create_dir('iterators_demo', if_exists='replace_force')


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table('iterators_demo/images', {'image': pxt.Image})
images = [
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000108.jpg',
    'https://raw.githubusercontent.com/pixeltable/pixeltable/release/docs/resources/images/000000000632.jpg',
]
t.insert({'image': image} for image in images)
t.head()


# %%NBQA-CELL-SEPe2a9c4
from PIL.Image import Image
from PIL.ImageEnhance import Brightness
from typing import Iterator, TypedDict


class GrayscaleOutput(TypedDict):
    brightness: float
    grayscale_image: Image


@pxt.iterator
def grayscale_iterator(
    image: Image, *, n: int
) -> Iterator[GrayscaleOutput]:
    grayscale_image = image.convert('L')
    enhancer = Brightness(grayscale_image)
    for brightness in [0.5 * (i + 1) for i in range(n)]:
        enhanced_image = enhancer.enhance(brightness)
        yield {
            'grayscale_image': enhanced_image,
            'brightness': brightness,
        }


# %%NBQA-CELL-SEPe2a9c4
v = pxt.create_view(
    'iterators_demo/grayscale',
    t,
    iterator=grayscale_iterator(t.image, n=3),
)
v.head()


# %%NBQA-CELL-SEPe2a9c4
v


# %%NBQA-CELL-SEPe2a9c4
from PIL import ImageOps


@pxt.iterator
def grayscale_iterator(
    image: Image, *, n: int, colorize: str | None = None
) -> Iterator[GrayscaleOutput]:
    grayscale_image = image.convert('L')
    if colorize is not None:
        grayscale_image = ImageOps.colorize(
            grayscale_image, black='black', white=colorize
        )
    enhancer = Brightness(grayscale_image)
    for brightness in [0.5 * (i + 1) for i in range(n)]:
        enhanced_image = enhancer.enhance(brightness)
        yield {
            'grayscale_image': enhanced_image,
            'brightness': brightness,
        }


# %%NBQA-CELL-SEPe2a9c4
v = pxt.create_view(
    'iterators_demo/grayscale',
    t,
    iterator=grayscale_iterator(t.image, n=3, colorize='red'),
    if_exists='replace',
)
v.head()


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'iterators_demo/images',
    {'image': pxt.Image},
    if_exists='replace_force',
)


# %%NBQA-CELL-SEPe2a9c4
v = pxt.create_view(
    'iterators_demo/grayscale',
    t,
    iterator=grayscale_iterator(
        t.image, n=3, colorize='invalid_color_name'
    ),
)


# %%NBQA-CELL-SEPe2a9c4
t.insert({'image': image} for image in images)


# %%NBQA-CELL-SEPe2a9c4
from PIL import ImageColor


@grayscale_iterator.validate
def _(bound_args: dict):
    color = bound_args.get('colorize')
    if color is not None:
        try:
            ImageColor.getrgb(color)
        except ValueError as exc:
            raise ValueError(f'Invalid color name: {color}') from exc


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'iterators_demo/images',
    {'input': pxt.Image},
    if_exists='replace_force',
)


# %%NBQA-CELL-SEPe2a9c4
v = pxt.create_view(
    'iterators_demo/grayscale',
    t,
    iterator=grayscale_iterator(
        t.input, n=3, colorize='invalid_color_name'
    ),
)


# %%NBQA-CELL-SEPe2a9c4
@pxt.iterator
class grayscale_iterator(pxt.PxtIterator[GrayscaleOutput]):
    # The parameters of __init__() determine the iterator arguments
    def __init__(
        self, image: Image, *, n: int, colorize: str | None = None
    ):
        self.image = image
        self.n = n
        self.colorize = colorize
        self.idx = 0

        grayscale_image = self.image.convert('L')
        if self.colorize is not None:
            grayscale_image = ImageOps.colorize(
                grayscale_image, black='black', white=self.colorize
            )
        self.enhancer = Brightness(grayscale_image)

    # Every class-based iterator *must* implement a __next__() method
    # whose return type is a `TypedDict`.
    def __next__(self) -> GrayscaleOutput:
        if self.idx >= self.n:
            raise StopIteration

        brightness = 0.5 * (self.idx + 1)
        enhanced_image = self.enhancer.enhance(brightness)
        self.idx += 1
        return {
            'grayscale_image': enhanced_image,
            'brightness': brightness,
        }

    # When defining a class-based iterator, validate() can optionally be specified
    # as a @classmethod rather than a standalone decorated function.
    @classmethod
    def validate(cls, bound_args: dict):
        color = bound_args.get('colorize')
        if color is not None:
            try:
                ImageColor.getrgb(color)
            except ValueError as exc:
                raise ValueError(f'Invalid color name: {color}') from exc


# %%NBQA-CELL-SEPe2a9c4
# Mark `grayscale_image` as an unstored column.
@pxt.iterator(unstored_cols=['grayscale_image'])
class grayscale_iterator(pxt.PxtIterator[GrayscaleOutput]):
    def __init__(
        self, image: Image, *, n: int, colorize: str | None = None
    ):
        self.image = image
        self.n = n
        self.colorize = colorize
        self.idx = 0

        grayscale_image = self.image.convert('L')
        if self.colorize is not None:
            grayscale_image = ImageOps.colorize(
                grayscale_image, black='black', white=self.colorize
            )
        self.enhancer = Brightness(grayscale_image)

    def __next__(self) -> GrayscaleOutput:
        if self.idx >= self.n:
            raise StopIteration

        brightness = 0.5 * (self.idx + 1)
        enhanced_image = self.enhancer.enhance(brightness)
        self.idx += 1
        return {
            'grayscale_image': enhanced_image,
            'brightness': brightness,
        }

    # seek() will always receive the `pos` of the row being sought. It
    # will also receive the previously stored values of any *stored*
    # output columns in the target row, as keyword arguments.
    def seek(self, pos: int, **kwargs):
        assert 0 <= pos < self.n
        # 'brightness' is a stored column, so it should always be
        # present. We don't need it to implement seek(), but for
        # purposes of illustration let's check that it's here.
        assert 'brightness' in kwargs

        self.idx = pos  # Reset the iterator to the sought position.

    # When defining a class-based iterator, validate() can optionally
    # be a @classmethod rather than a standalone decorated function.
    @classmethod
    def validate(cls, bound_args: dict):
        color = bound_args.get('colorize')
        if color is not None:
            try:
                ImageColor.getrgb(color)
            except ValueError as exc:
                raise ValueError(f'Invalid color name: {color}') from exc


# %%NBQA-CELL-SEPe2a9c4
t = pxt.create_table(
    'iterators_demo/images',
    {'image': pxt.Image},
    if_exists='replace_force',
)
t.insert({'image': image} for image in images)


# %%NBQA-CELL-SEPe2a9c4
v = pxt.create_view(
    'iterators_demo/grayscale',
    t,
    iterator=grayscale_iterator(t.image, n=3),
)
v.head()


# %%NBQA-CELL-SEPe2a9c4
# Check that we have random access to arbitrary rows in the view.
v.where(v.pos == 2).collect()
