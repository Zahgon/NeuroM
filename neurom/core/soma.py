# Copyright (c) 2015, Ecole Polytechnique Federale de Lausanne, Blue Brain Project
# All rights reserved.
#
# This file is part of NeuroM <https://github.com/BlueBrain/NeuroM>
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
#     1. Redistributions of source code must retain the above copyright
#        notice, this list of conditions and the following disclaimer.
#     2. Redistributions in binary form must reproduce the above copyright
#        notice, this list of conditions and the following disclaimer in the
#        documentation and/or other materials provided with the distribution.
#     3. Neither the name of the copyright holder nor the names of
#        its contributors may be used to endorse or promote products
#        derived from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
# ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
# WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY
# DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
# (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
# LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
# ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
# (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
# SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

"""Soma classes and functions."""
import math
import warnings

import morphio
import numpy as np
from morphio import SomaError, SomaType

from neurom import morphmath
from neurom.core.dataformat import COLS


class Soma:
    """Base class for a soma.

    Holds a list of raw data rows corresponding to soma points
    and provides iterator access to them.
    """

    def __init__(self, morphio_soma):
        """Constructor.

        Args:
            morphio_soma (morphio.Soma): instance of soma of MorphIO class
        """
        self._morphio_soma = morphio_soma

    def to_morphio(self):
        """Return morphio instance."""
        return self._morphio_soma

    @property
    def center(self):
        """Obtain the center from the first stored point."""
        pass

    @property
    def radius(self):
        """Return radius of soma."""
        pass

    def iter(self):
        """Iterator to soma contents."""
        return iter(self.points)

    @property
    def points(self):
        """Get the set of (x, y, z, r) points this soma."""
        pass

    @property
    def area(self):
        """Calculate soma area."""
        pass

    @property
    def volume(self):
        """Calculate soma volume."""
        pass

    def overlaps(self, points, exclude_boundary=False):
        """Check that the given points are located inside the soma."""
        pass


class SomaSinglePoint(Soma):
    """Type A: 1point soma.

    Represented by a single point.
    """

    def __str__(self):
        """Return a string representation."""
        return 'SomaSinglePoint(%s) <center: %s, radius: %s>' % (
            repr(self.points),
            self.center,
            self.radius,
        )


class SomaCylinders(Soma):
    """Soma composed of cylinders (like in SWC).

    points describe the locations of the cylinder start/end points, with
    their respective radii, much like how neurites are described:

        ex::

                             /)
                            / o)
                    ______ /  )
                (|)      ) / /
                ( o )    o )/
                (|)_____ )

      Here we have a 'side-view', with each 'o' representing a point, and the
      radius is the height of a '|' character, and the ')' try and show the
      curvature of the cylinger

    Note: when, as in the case above, the cylinder center points don't lie
    in a line, then the overlap between cylinders isn't taken into account for
    the area calculation
    """

    def __str__(self):
        """Return a string representation."""
        return 'SomaCylinders(%s) <center: %s, virtual radius: %s>' % (
            repr(self.points),
            self.center,
            self.radius,
        )


class SomaNeuromorphoThreePointCylinders(SomaCylinders):
    """NeuroMorpho compatible soma.

    Reference:
        http://neuromorpho.org/SomaFormat.html

        Quote (Tue Feb 28 14:26:56 CET 2017):
        The first point constitutes the center of the soma, with coordinates (xs, ys,
        zs) corresponding to the average of all the points in the single contour. An
        equivalent radius (rs) is computed as the average distance of each point of the
        single contour from this center. The first point is assigned parent ID -1 as is
        standard for the root in the SWC format. The second and third soma points, as
        well as all starting points (roots) of dendritic and axonal arbors have this
        first point as the parent (parent ID 1). The x and z coordinates as well as the
        radius of both the second and third soma points are the same as that of the
        first point. The y coordinates of the second and third points are shifted by -rs
        and +rs, respectively (Figure 2). The surface area of this soma cylinder equals
        the surface area of a sphere of radius rs.
    """

    def __init__(self, morphio_soma):
        """Initialize a SomaNeuromorphoThreePointCylinders object."""
        super().__init__(morphio_soma)
        # X    Y     Z   R    P
        # xs ys      zs rs   -1
        # xs (ys-rs) zs rs    1
        # xs (ys+rs) zs rs    1

        r1, r2, r3 = 0.5 * morphio_soma.diameters

        # make sure the above invariant holds
        assert np.isclose(r1, r2) and np.isclose(r1, r3), 'All radii must be the same'

        if r1 < 1e-5:
            warnings.warn('Zero radius for {}'.format(self))

    def __str__(self):
        """Return a string representation."""
        return 'SomaNeuromorphoThreePointCylinders(%s) <center: %s, radius: %s>' % (
            repr(self.points),
            self.center,
            self.radius,
        )


class SomaSimpleContour(Soma):
    """Type C: multiple points soma.

    Represented by a contour.

    The equivalent radius as the average distance to the center.

    Note: This doesn't currently check to see if the contour is in a plane. Also
    the radii of the points are not taken into account.
    """

    def __str__(self):
        """Return a string representation."""
        return 'SomaSimpleContour(%s) <center: %s, radius: %s>' % (
            repr(self.points),
            self.center,
            self.radius,
        )


def _morphio_soma(soma):
    """Return morphio soma."""
    pass


def _dispatch_soma_functions(soma, dispatch_mapping, **kwargs):
    pass


def get_center(soma):
    """Calculate soma center."""
    pass


def _first_point(morphio_soma):
    """Return the first point."""
    pass


def _first_point_or_none(morphio_soma):
    """Return first point if there is at least one point or None otherwise."""
    pass


def _centroid(morphio_soma):
    """Return the centroid of the soma points."""
    pass


def get_radius(soma):
    """Calculate soma radius."""
    pass


def _soma_single_point_radius(morphio_soma):
    """Return first radius."""
    pass


def _soma_cylinders_radius(morphio_soma):
    """Calculate radius calculated from the cylinder area."""
    pass


def _soma_three_point_cylinders_radius(morphio_soma):
    """Calculate three-point-cylinder radius."""
    pass


def _soma_simple_contour_radius(morphio_soma):
    """Calculate average contour distance from center of soma."""
    pass


def get_area(soma):
    """Calculate soma area."""
    pass


def _soma_single_point_area(morphio_soma):
    """Calculate soma area as a sphere."""
    pass


def _soma_undefined_area(morphio_soma):
    """Calculate soma as a sphere."""
    pass


def _soma_cylinders_area(morphio_soma):
    """Calculate soma area as a sum of cylinder surfaces withouts caps."""
    pass


def _soma_three_point_cylinders_area(morphio_soma):
    """Calculate soma area as a cylinder comprised of three points with the same radius."""
    pass


def get_volume(soma):
    """Calculate soma volume."""
    pass


def _soma_single_point_volume(morphio_soma):
    """Calculate soma volume as a sphere."""
    pass


def _soma_undefined_volume(morphio_soma):
    """Calculate soma volume as a sphere."""
    pass


def _soma_cylinders_volume(morphio_soma):
    """Calculate soma volume as a sum of cylinder volumes."""
    pass


def _soma_three_point_cylinders_volume(morphio_soma):
    """Calculate soma volume as a cylinder of three points and same radius."""
    pass


def check_overlaps(soma, points, exclude_boundary=False):
    """Check if soma overlaps with points."""
    pass


def _soma_undefined_overlaps(morphio_soma, points, exclude_boundary):
    """Check if points overlap with soma approximated as a sphere."""
    pass


def _soma_cylinders_overlaps(morphio_soma, points, exclude_boundary):
    """Check if points overlap with soma approximated as a collection of cylinders."""
    pass


def _soma_simple_contour_overlaps(morphio_soma, points, exclude_boundary):
    """Check if points overlap with soma approximated as a contour."""
    pass


def make_soma(morphio_soma):
    """Make a soma object from a MorphIO soma.

    Args:
        morphio_soma(morphio.Soma): soma instance of MorphIO
    """
    soma_builders = {
        SomaType.SOMA_SINGLE_POINT: SomaSinglePoint,
        SomaType.SOMA_CYLINDERS: SomaCylinders,
        SomaType.SOMA_NEUROMORPHO_THREE_POINT_CYLINDERS: SomaNeuromorphoThreePointCylinders,
        SomaType.SOMA_SIMPLE_CONTOUR: SomaSimpleContour,
        SomaType.SOMA_UNDEFINED: Soma,
    }

    builder = soma_builders.get(morphio_soma.type)
    if builder is None:
        raise SomaError(f'No NeuroM constructor for MorphIO soma type: {morphio_soma.type}')
    return builder(morphio_soma)
