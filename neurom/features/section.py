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

"""Section functions and functional tools."""

import numpy as np

from neurom import morphmath as mm
from neurom.core.dataformat import COLS
from neurom.core.morphology import Section, iter_segments
from neurom.morphmath import interval_lengths


def section_points(section):
    """Returns the points in the section."""
    pass


def section_path_length(section, stop_node=None):
    """Path length from section to root.

    Args:
        section: Section object.
        stop_node: Node to stop the upstream traversal. If None, it stops when no parent is found.
    """
    pass


def section_length(section):
    """Length of a section."""
    return section.length


def section_volume(section):
    """Volume of a section."""
    pass


def section_area(section):
    """Surface area of a section."""
    pass


def section_tortuosity(section):
    """Tortuosity of a section.

    The tortuosity is defined as the ratio of the path length of a section
    and the euclidian distnce between its end points.

    The path length is the sum of distances between consecutive points.

    If the section contains less than 2 points, the value 1 is returned.
    """
    pass


def section_end_distance(section):
    """End to end distance of a section.

    The end to end distance of a section is defined as
    the euclidian distnce between its end points.

    If the section contains less than 2 points, the value 0 is returned.
    """
    pass


def branch_order(section):
    """Branching order of a tree section.

    The branching order is defined as the depth of the tree section.

    Note:
        The first level has branch order 1.
    """
    pass


def taper_rate(section):
    """Taper rate from fit along a section."""
    pass


def number_of_segments(section):
    """Returns the number of segments within a section."""
    pass


def segment_lengths(section, prepend_zero=False):
    """Returns the list of segment lengths within the section."""
    pass


def segment_areas(section):
    """Returns the list of segment areas within the section."""
    pass


def segment_volumes(section):
    """Returns the list of segment volumes within the section."""
    pass


def segment_mean_radii(section):
    """Returns the list of segment mean radii within the section."""
    pass


def segment_midpoints(section):
    """Returns the list of segment midpoints within the section."""
    pass


def segment_midpoint_radial_distances(section, origin=None):
    """Returns the list of segment midpoint radial distances to the origin."""
    pass


def segment_taper_rates(section):
    """Returns the list of segment taper rates within the section."""
    pass


def section_radial_distance(section, origin):
    """Return the radial distances of a tree section to a given origin point.

    The radial distance is the euclidian distance between the
    end-point point of the section and the origin point in question.

    Arguments:
        section: neurite section object
        origin: point to which distances are measured. It must have at least 3\
            components. The first 3 components are (x, y, z).
    """
    pass


def section_meander_angles(section):
    """Inter-segment opening angles in a section."""
    pass


def strahler_order(section):
    """Branching order of a tree section.

    The strahler order is the inverse of the branch order,
    since this is computed from the tips of the tree
    towards the root.

    This implementation is a translation of the three steps described in
    Wikipedia (https://en.wikipedia.org/wiki/Strahler_number):

       - If the node is a leaf (has no children), its Strahler number is one.
       - If the node has one child with Strahler number i, and all other children
         have Strahler numbers less than i, then the Strahler number of the node
         is i again.
       - If the node has two or more children with Strahler number i, and no
         children with greater number, then the Strahler number of the node is
         i + 1.

    No efforts have been invested in making it computationnaly efficient, but
    it computes acceptably fast on tested morphologies (i.e., no waiting time).
    """
    pass


def locate_segment_position(section, fraction):
    """Segment ID / offset corresponding to a given fraction of section length."""
    pass


def section_mean_radius(section):
    """Compute the mean radius of a section weighted by segment lengths."""
    pass


def downstream_pathlength(section, iterator_type=Section.ipreorder):
    """Compute the total downstream length starting from a section."""
    pass
