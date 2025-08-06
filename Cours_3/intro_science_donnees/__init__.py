import glob
import inspect
import math
import os
from typing import Callable, Iterable, List, Optional, cast

from pygments import highlight  # type: ignore
from pygments.lexers import PythonLexer  # type: ignore
from pygments.formatters import HtmlFormatter  # type: ignore
from IPython.display import display, HTML  # type: ignore
import numpy as np  # type: ignore
import pandas as pd  # type: ignore
from PIL import Image  # type: ignore
from matplotlib.figure import Figure  # type: ignore

from . import data


def id2mail(id: str) -> str:
    """
    Return eCampus e-mail from student first.last id
    """
    return f"{id}@universite-paris-saclay.fr"


def show_source(function: Callable) -> None:
    code = inspect.getsource(function)
    lexer = PythonLexer()
    formatter = HtmlFormatter(cssclass="pygments")
    html_code = highlight(code, lexer, formatter)
    css = formatter.get_style_defs(".pygments")
    html = f"<style>{css}</style>{html_code}"
    display(HTML(html))  # type: ignore


def code_checker(command: str) -> None:
    import subprocess

    result = subprocess.run(command.split(), capture_output=True)
    if result.returncode:
        print()
        raise RuntimeError(
            f"La commande {command} a émis des avertissements:\n\n"
            + result.stdout.decode()
        )


def load_images(datadir: str, pattern: str = "*.png") -> pd.Series:
    """
    Return all the images in `datadir` whose name match the pattern

    The images are returned as a Panda Series, with the image file
    names as indices.

    Example:

    This returns all png images in `dataset/` whose name starts
    with `a`:

        >>> images = load_images('dataset', 'a*.png')

    The names of the files serve as index:

        >>> images.index
    """
    paths = sorted(glob.glob(os.path.join(datadir, pattern)))
    images = [Image.open(path) for path in paths]
    names = [os.path.basename(path) for path in paths]
    return pd.Series(images, names)


def image_grid(
    images: List[Image.Image], columns: int = 5, titles: Optional[Iterable] = None
) -> Figure:
    """
    Return a figure holding the images arranged in a grid

    Optionally the number of columns and/or image titles can be provided.

    Example:

         >>> image_grid(images)
         >>> image_grid(images, titles=[....])

    """
    rows = math.ceil(1.0 * len(images) / columns)
    fig = Figure(figsize=(10, 10.0 * rows / columns))
    if titles is None:
        titles = range(len(images))
    for k, (img, title) in enumerate(zip(images, titles)):
        ax = fig.add_subplot(rows, columns, k + 1)
        ax.imshow(img, cmap="gray")
        ax.tick_params(axis="both", labelsize=0, length=0)
        ax.grid(visible=False)
        ax.set_xlabel(title, labelpad=-4)
    return fig


def animation(images: List[Image.Image], file: str) -> None:
    """
    Génère une animation à partir d'une liste d'images

    L'animation est enregistrée sous forme de gif animée dans le
    fichier `file`.
    """
    # Convert np arrays to PIL images
    images = [
        (Image.fromarray(img) if isinstance(img, np.ndarray) else img) for img in images
    ]
    # Convert all images to RGB for concistency
    images = [img.convert("RGB") for img in images]
    # Resize all images to the same size
    width = max([img.width for img in images])
    height = max([img.height for img in images])
    images = [img.resize((width, height)) for img in images]
    # Export to animated gif
    images[0].save(
        "video.gif", save_all=True, append_images=images[1:], duration=500, loop=0
    )


def video(images: List[Image.Image], video_name: str) -> None:

    import cv2  # type: ignore

    def cv_image(img: Image.Image) -> np.ndarray:
        M = np.array(img)
        if len(M.shape) == 3:
            return cast(np.ndarray, cv2.cvtColor(M, cv2.COLOR_RGB2BGR))
        else:
            m = np.max(M) * 1.0
            M = M * 255.0 / m
            M = M.astype("uint8")
            return cast(np.ndarray, cv2.cvtColor(M, cv2.COLOR_GRAY2BGR))

    cvimages = [cv_image(img) for img in images]

    frame = cvimages[0]
    height, width, layers = frame.shape

    # Choix du codec AVC 1 qui semble un des plus portable
    # https://en.wikipedia.org/wiki/Advanced_Video_Coding
    fourcc = cv2.VideoWriter_fourcc(*"avc1")
    # fourcc = cv2.VideoWriter_fourcc(*'XVID')    # *'PIM1')
    video = cv2.VideoWriter(video_name, fourcc, 2, (width, height))

    for image in cvimages[1:]:
        video.write(cv2.resize(image, (width, height)))

    cv2.destroyAllWindows()
    video.release()
