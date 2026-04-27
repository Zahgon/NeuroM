# Copyright (c) 2020, Ecole Polytechnique Federale de Lausanne, Blue Brain Project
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

"""Morphology features.

Any public function from this namespace can be called via the features mechanism. If calling
directly the function in this namespace can only accept a morphology as its input. If you want to
apply it to a morphology population then you must use the features mechanism e.g. ``features.get``.
The features mechanism does not allow you to apply these features to neurites.

>>> import neurom
>>> from neurom import features
>>> m = neurom.load_morphology("tests/data/swc/Neuron.swc")
>>> result = features.get('soma_surface_area', m)
>>> population = neurom.load_morphologies("tests/data/valid_set")
>>> result = features.get('sholl_crossings', population)

For more details see :ref:`features`.
"""

import warnings
from collections.abc import Iterable
from functools import partial

import numpy as np

import neurom.core.soma
from neurom import morphmath
from neurom.core.dataformat import COLS
from neurom.core.morphology import (
    Morphology,
    iter_neurites,
    iter_points,
    iter_sections,
    iter_segments,
)
from neurom.core.types import NeuriteType
from neurom.core.types import tree_type_checker as is_type
from neurom.exceptions import NeuroMError
from neurom.features import NameSpace, feature
from neurom.features import neurite as nf
from neurom.features import section as sf
from neurom.morphmath import convex_hull
from neurom.utils import flatten, str_to_plane

feature = partial(feature, namespace=NameSpace.NEURON)


def _assert_soma_center(morph):
    if morph.soma.center is None:
        raise NeuroMError(
            f"The morphology named '{morph.name}' has no soma so the feature can not be computed."
        )
    return morph


def _map_neurites(function, morph, neurite_type):
    pass


def _map_neurite_root_nodes(function, morph, neurite_type):
    pass


def _filter_mode(obj, neurite_type):
    pass


def _get_sections(morph, neurite_type):
    pass


def _get_segments(morph, neurite_type):
    pass


def _get_points(morph, neurite_type):
    pass


@feature(shape=())
def soma_volume(morph):
    """Get the volume of a morphology's soma."""
    pass


@feature(shape=())
def soma_surface_area(morph):
    """Get the surface area of a morphology's soma.

    Note:
        The surface area is calculated by assuming the soma is spherical.
    """
    pass


@feature(shape=())
def soma_radius(morph):
    """Get the radius of a morphology's soma."""
    pass


@feature(shape=())
def max_radial_distance(morph, origin=None, neurite_type=NeuriteType.all):
    """Get the maximum radial distances of the termination sections."""
    pass


@feature(shape=(...,))
def section_radial_distances(morph, origin=None, neurite_type=NeuriteType.all):
    """Section radial distances."""
    pass


@feature(shape=(...,))
def section_term_radial_distances(morph, origin=None, neurite_type=NeuriteType.all):
    """Get the radial distances of the termination sections."""
    pass


@feature(shape=(...,))
def section_bif_radial_distances(morph, origin=None, neurite_type=NeuriteType.all):
    """Get the radial distances of the bifurcation sections."""
    pass


@feature(shape=(...,))
def segment_radial_distances(morph, origin=None, neurite_type=NeuriteType.all):
    """Ger the radial distances of the segments."""
    pass


@feature(shape=(...,))
def number_of_sections_per_neurite(morph, neurite_type=NeuriteType.all):
    """List of numbers of sections per neurite."""
    pass


@feature(shape=(...,))
def total_length_per_neurite(morph, neurite_type=NeuriteType.all):
    """Neurite lengths."""
    pass


@feature(shape=(...,))
def total_area_per_neurite(morph, neurite_type=NeuriteType.all):
    """Neurite areas."""
    pass


@feature(shape=(...,))
def total_volume_per_neurite(morph, neurite_type=NeuriteType.all):
    """Neurite volumes."""
    pass


@feature(shape=(...,))
def trunk_origin_azimuths(morph, neurite_type=NeuriteType.all):
    """Get a list of all the trunk origin azimuths of a morph.

    The azimuth is defined as Angle between x-axis and the vector
    defined by (initial tree point - soma center) on the x-z plane.

    The range of the azimuth angle [-pi, pi] radians
    """
    pass


@feature(shape=(...,))
def trunk_origin_elevations(morph, neurite_type=NeuriteType.all):
    """Get a list of all the trunk origin elevations of a morph.

    The elevation is defined as the angle between x-axis and the
    vector defined by (initial tree point - soma center)
    on the x-y half-plane.

    The range of the elevation angle [-pi/2, pi/2] radians
    """
    pass


@feature(shape=(...,))
def trunk_vectors(morph, neurite_type=NeuriteType.all):
    """Calculate the vectors between all the trunks of the morphology and the soma center."""
    pass


@feature(shape=(...,))
def trunk_angles(
    morph,
    neurite_type=NeuriteType.all,
    coords_only="xy",
    sort_along="xy",
    consecutive_only=True,
):
    """Calculate the angles between all the trunks of the morph.

    By default, the angles are defined on the x-y plane and the trees are sorted from the y axis
    and anticlock-wise.

    Args:
        morph: The morphology to process.
        neurite_type: Only the neurites of this type are considered.
        coords_only: Consider only the coordinates listed in this argument (should be a combination
            of 'x', 'y' and 'z').
        sort_along: Sort angles according to the given plane (should be 'xy', 'xz' or 'yz') before
            computing the angles between the trunks.
        consecutive_only: Compute only the angles between consecutive trunks (the default order of
            neurite trunks is the same as the one used by
            :func:`neurom.core.morphology.iter_neurites` but this order can be changed using the
            `sort_along` parameter).

    Returns:
        list[[float]] or list[float]:
            The angles between each trunk and all the others. If ``consecutive_only`` is ``True``,
            only the angle with the next trunk is returned for each trunk.
    """
    pass


@feature(shape=(...,))
def trunk_angles_inter_types(
    morph,
    source_neurite_type=NeuriteType.apical_dendrite,
    target_neurite_type=NeuriteType.basal_dendrite,
    closest_component=None,
):
    """Calculate the angles between the trunks of the morph of a source type to target type.

    Args:
        morph: The morphology to process.
        source_neurite_type: Only the neurites of this type are considered as sources.
        target_neurite_type: Only the neurites of this type are considered as targets.
        closest_component:
            If ``closest_component`` is not ``None``, only one element is returned for each neurite
            of source type:

            * if set to 0, the one with the lowest absolute 3d angle is returned.
            * if set to 1, the one with the lowest absolute elevation angle is returned.
            * if set to 2, the one with the lowest absolute azimuth angle is returned.

    Returns:
        list[list[float]] or list[float]:
            If ``closest_component`` is ``None``, a list of 3 elements is returned for each couple
            of neurites:

            * the absolute 3d angle between the two vectors.
            * the elevation angle (or polar angle) between the two vectors.
            * the azimuth angle between the two vectors.

            If ``closest_component`` is not ``None``, only one of these values is returned for each
            couple.
    """
    pass


@feature(shape=(...,))
def trunk_angles_from_vector(
    morph,
    neurite_type=NeuriteType.all,
    vector=None,
):
    """Calculate the angles between the trunks of the morph of a given type and a given vector.

    Args:
        morph: The morphology to process.
        neurite_type: Only the neurites of this type are considered.
        vector: The reference vector. If ``None``, the reference vector is set to ``(0, 1, 0)``.

    Returns:
        list[list[float]]:
            For each neurite, an array with 3 elements is returned:

            * the absolute 3d angle between the two vectors.
            * the elevation angle (or polar angle) between the two vectors.
            * the azimuth angle between the two vectors.
    """
    pass


@feature(shape=(...,))
def trunk_origin_radii(
    morph,
    neurite_type=NeuriteType.all,
    min_length_filter=None,
    max_length_filter=None,
):
    """Radii of the trunk sections of neurites in a morph.

    .. warning::
        If ``min_length_filter`` and / or ``max_length_filter`` is given, the points are filtered
        and the mean radii of the remaining points is returned.
        Note that if the ``min_length_filter`` is greater than the path distance of the last point
        of the first section, the radius of this last point is returned.

    Args:
        morph: The morphology to process.
        neurite_type: Only the neurites of this type are considered.
        min_length_filter: The min length from which the neurite points are considered.
        max_length_filter: The max length from which the neurite points are considered.

    Returns:
        list[float]:
            * if ``min_length_filter`` and ``max_length_filter`` are ``None``, the radii of the
              first point of each neurite are returned.
            * else the mean radius of the points between the given ``min_length_filter`` and
              ``max_length_filter`` are returned.
    """
    pass


@feature(shape=(...,))
def trunk_section_lengths(morph, neurite_type=NeuriteType.all):
    """List of lengths of trunk sections of neurites in a morph."""
    pass


@feature(shape=())
def number_of_neurites(morph, neurite_type=NeuriteType.all):
    """Number of neurites in a morph."""
    pass


@feature(shape=(...,))
def neurite_volume_density(morph, neurite_type=NeuriteType.all):
    """Get volume density per neurite."""
    pass


@feature(shape=(...,))
def sholl_crossings(morph, neurite_type=NeuriteType.all, center=None, radii=None):
    """Calculate crossings of neurites.

    Args:
        morph(Morphology|list): morphology or a list of neurites
        neurite_type(NeuriteType): Type of neurite to use. By default ``NeuriteType.all`` is used.
        center(Point): center point, if None then soma center is taken
        radii: iterable of floats for which crossings will be counted,
            if None then soma radius is taken

    Returns:
        Array of same length as radii, with a count of the number of crossings
        for the respective radius

    This function can also be used with a list of sections, as follow::

        secs = (sec for sec in nm.iter_sections(morph) if complex_filter(sec))
        sholl = nm.features.neuritefunc.sholl_crossings(secs,
                                                        center=morph.soma.center,
                                                        radii=np.arange(0, 1000, 100))
    """
    pass


@feature(shape=(...,))
def sholl_frequency(morph, neurite_type=NeuriteType.all, step_size=10, bins=None):
    """Perform Sholl frequency calculations on a morph.

    Args:
        morph(Morphology): a morphology
        neurite_type(NeuriteType): which neurites to operate on
        step_size(float): step size between Sholl radii
        bins: iterable of floats defining custom binning to use for the Sholl radii.
            If None, it uses intervals of step_size between min and max radii of ``morphologies``.

    Note:
        Given a morphology, the soma center is used for the concentric circles,
        which range from the soma radii, and the maximum radial distance
        in steps of `step_size`. Each segment of the morphology is tested, so a neurite that
        bends back on itself, and crosses the same Sholl radius will get counted as
        having crossed multiple times.

        If a `neurite_type` is specified and there are no trees corresponding to it, an empty
        list will be returned.
    """
    pass


def _extent_along_axis(morph, axis, neurite_type):
    """Returns the total extent of the morpholog neurites.

    The morphology is filtered by neurite type and the extent is calculated
    along the coordinate axis direction (e.g. COLS.X).
    """
    pass


@feature(shape=())
def total_width(morph, neurite_type=NeuriteType.all):
    """Extent of morphology along axis x."""
    pass


@feature(shape=())
def total_height(morph, neurite_type=NeuriteType.all):
    """Extent of morphology along axis y."""
    pass


@feature(shape=())
def total_depth(morph, neurite_type=NeuriteType.all):
    """Extent of morphology along axis z."""
    pass


@feature(shape=())
def volume_density(morph, neurite_type=NeuriteType.all):
    """Get the volume density.

    The volume density is defined as the ratio of the neurite volume and
    the volume of the morphology's enclosing convex hull

    .. note:: Returns `np.nan` if the convex hull computation fails or there are not points
              available due to neurite type filtering.
    """
    pass


def _unique_projected_points(morph, projection_plane, neurite_type):
    pass


@feature(shape=())
def aspect_ratio(morph, neurite_type=NeuriteType.all, projection_plane="xy"):
    """Calculates the min/max ratio of the principal direction extents along the plane.

    Args:
        morph: Morphology object.
        neurite_type: The neurite type to use. By default all neurite types are used.
        projection_plane: Projection plane to use for the calculation. One of ('xy', 'xz', 'yz').

    Returns:
        The aspect ratio feature of the morphology points.
    """
    pass


@feature(shape=())
def circularity(morph, neurite_type=NeuriteType.all, projection_plane="xy"):
    """Calculates the circularity of the morphology points along the plane.

    The circularity is defined as the 4 * pi * area of the convex hull over its
    perimeter.

    Args:
        morph: Morphology object.
        neurite_type: The neurite type to use. By default all neurite types are used.
        projection_plane: Projection plane to use for the calculation. One of
            ('xy', 'xz', 'yz').

    Returns:
        The circularity of the morphology points.
    """
    pass


@feature(shape=())
def shape_factor(morph, neurite_type=NeuriteType.all, projection_plane="xy"):
    """Calculates the shape factor of the morphology points along the plane.

    The shape factor is defined as the ratio of the convex hull area over max squared
    pairwise distance of the morphology points.

    Args:
        morph: Morphology object.
        neurite_type: The neurite type to use. By default all neurite types are used.
        projection_plane: Projection plane to use for the calculation. One of
            ('xy', 'xz', 'yz').

    Returns:
        The shape factor of the morphology points.
    """
    pass


@feature(shape=())
def length_fraction_above_soma(morph, neurite_type=NeuriteType.all, up="Y"):
    """Returns the length fraction of the segments that have their midpoints higher than the soma.

    Args:
        morph: Morphology object.
        neurite_type: The neurite type to use. By default all neurite types are used.
        up: The axis along which the computation is performed. One of ('X', 'Y', 'Z').

    Returns:
        The fraction of neurite length that lies on the right of the soma along the given axis.
    """
    pass
