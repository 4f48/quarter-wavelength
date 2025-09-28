# Copyright (C) 2025 Olivér Pirger
#
# This program is free software: you can redistribute it
# and/or modify it under the terms of the GNU General Public License
# version 3 as published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

from scipy import constants

def main():
    freq = float(input("frequency (MHz): "))
    wavelength = constants.c / (freq * 1000000)
    print(f"quarter wavelength: {wavelength / 4:.4f} m")


if __name__ == "__main__":
    main()
