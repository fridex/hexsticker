hexsticker
----------

Produce hexagon stickers automatically from an image in compliance with the `Stickers Standard <https://sticker.how/>`_.


Installation
============

.. code-block:: console

  $ pip install hexsticker


After the installation step listed above, you will be able to use the `hexsticker` command:

.. code-block:: console

  $ hexsticker --help

Arch Linux
^^^^^^^^^^

There is an AUR package available here: https://aur.archlinux.org/packages/hexsticker

For example with ``yay`` you can install it like this:

.. code-block:: console

  $ yay -S hexsticker


Requirements
============

* Python 3.6+


Examples
========

Let's create a hexagon sticker for the `Selinon project <https://github.com/selinon>`_.

Here is the input image:

.. figure:: https://raw.githubusercontent.com/fridex/hexsticker/master/fig/input/selinon.png
   :alt: Selinon input logo
   :align: center

Let's create a hexagon sticker:

.. code-block:: console

  $ hexsticker selinon.png -o selinon-sticker-1.png
  INFO:hexsticker.create:Writing output to 'selinon-sticker-1.png'


The resulting image is:

.. figure:: https://raw.githubusercontent.com/fridex/hexsticker/master/fig/output/selinon-sticker-1.png
   :alt: Selinon hexagon sticker sticker 1
   :align: center
   :scale: 50%

As can be seen above, there are some parts cut off - let's add some padding to the image:

.. code-block:: console

  $ hexsticker input/selinon.png -o output/selinon-sticker-2.png --padding-size 25
  INFO:hexsticker.create:Writing output to 'selinon-sticker-2.png'


.. figure:: https://raw.githubusercontent.com/fridex/hexsticker/master/fig/output/selinon-sticker-2.png
   :alt: Selinon hexagon sticker sticker 2
   :align: center
   :scale: 50%


The padded part is white by default - that's why there are missing spikes of hexagon. Let's set color of padded area to the same color as background color of the original image:

.. code-block:: console

  $ hexsticker input/selinon.png -o output/selinon-sticker-3.png --padding-size 25 --padding-color '#66cfa7'
  INFO:hexsticker.create:Writing output to 'selinon-sticker-3.png'

.. figure:: https://raw.githubusercontent.com/fridex/hexsticker/master/fig/output/selinon-sticker-3.png
   :alt: Selinon hexagon sticker sticker 3
   :align: center
   :scale: 50%


Nice! What we could do next? Let's try to add a hexagon border:

.. code-block:: console

  $ hexsticker input/selinon.png -o output/selinon-sticker-4.png --padding-size 25 --padding-color '#66cfa7' --border-size 35
  INFO:hexsticker.create:Writing output to 'selinon-sticker-4.png'


.. figure:: https://raw.githubusercontent.com/fridex/hexsticker/master/fig/output/selinon-sticker-4.png
   :alt: Selinon hexagon sticker sticker 4
   :align: center
   :scale: 50%

Ehm, the default black one does not look that good in this case. Let's try some color that fits color scheme:

.. code-block:: console

  $ hexsticker input/selinon.png -o output/selinon-sticker-5.png --padding-size 25 --padding-color '#66cfa7' --border-size 35 --border-color '#197a9f'
  INFO:hexsticker.create:Writing output to 'selinon-sticker-5.png'


.. figure:: https://raw.githubusercontent.com/fridex/hexsticker/master/fig/output/selinon-sticker-5.png
   :alt: Selinon hexagon sticker sticker 5
   :align: center
   :scale: 50%

Note that the edges of the hexagon look a little jagged. You can add ``--supersample 2`` to the previous command to remedy this. The number given sets the scale factor to use. Greater values result in a smoother result, at the expense of higher memory usage. This effect has diminishing returns; usually a value of 2 is enough for a nice result and going higher than 4 does not make much noticeable improvement.

As you can see, this tool can automate creation of hexagon stickers so they respect the hexagon standard. Feel free to additionally adjust the resulting image of your logo or the input image.

This tool supports only raster graphics.

Output formats and transparency
===============================

The output extension determines the format. By default, a JPEG input such as
``photo.jpg`` produces ``photo-sticker.jpg`` with white corners. JPEG, BMP and EPS
use a solid background. Set ``--background-color`` to change the color behind
transparent pixels and around the hexagon.

For transparent corners, choose PNG, TIFF or GIF. GIF supports only fully
transparent or fully opaque pixels.

.. code-block:: console

  $ hexsticker photo.jpg -o sticker.png
  $ hexsticker logo.png -o sticker.jpg --background-color '#66cfa7'
  $ hexsticker logo.png --opaque

Use ``--opaque`` to flatten even a PNG onto a solid background, or
``--transparent`` to require an output format that supports transparency.
Requesting transparency for JPEG, BMP or EPS, or specifying a translucent
background color for opaque output, raises an error before writing the file.

Running from repo
=================

To run hexsticker from repository run the following commands:

.. code-block:: console

  $ git clone https://github.com/fridex/hexsticker  # or use ssh
  $ cd hexsticker
  $ pip3 install -r requirements.txt --user
  $ export PYTHONPATH='.'
  $ ./hexsticker-cli --help

