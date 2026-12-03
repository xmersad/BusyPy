# _build_config.py.in is converted into _build_config.py during the meson build process.

from __future__ import annotations


def build_config() -> dict[str, str]:
    """
    Return a dictionary containing build configuration settings.

    All dictionary keys and values are strings, for example ``False`` is
    returned as ``"False"``.

        .. versionadded:: 1.1.0
    """
    return dict(
        # Python settings
        python_version="3.14",
        python_install_dir=r"/usr/lib/python3.14/site-packages/",
        python_path=r"/home/mersad/Documents/Embedded-Linux/Buildroot/buildroot-2026.08.2/output/host/bin/python3",

        # Package versions
        contourpy_version="1.3.3",
        meson_version="1.11.1",
        mesonpy_version="0.19.0",
        pybind11_version="3.0.1",

        # Misc meson settings
        meson_backend="ninja",
        build_dir=r"/home/mersad/Documents/Embedded-Linux/Buildroot/buildroot-2026.08.2/output/build/python-contourpy-1.3.3/buildroot-build/lib/contourpy/util",
        source_dir=r"/home/mersad/Documents/Embedded-Linux/Buildroot/buildroot-2026.08.2/output/build/python-contourpy-1.3.3/lib/contourpy/util",
        cross_build="True",

        # Build options
        build_options=r"-Dbuildtype=release -Dprefix=/usr -Dlibdir=lib -Ddefault_library=shared -Db_pie=false -Db_staticpic=true -Dstrip=false -Dbuild.pkg_config_path=/home/mersad/Documents/Embedded-Linux/Buildroot/buildroot-2026.08.2/output/host/lib/pkgconfig -Dbuild.cmake_prefix_path=/home/mersad/Documents/Embedded-Linux/Buildroot/buildroot-2026.08.2/output/host/lib/cmake --cross-file=/home/mersad/Documents/Embedded-Linux/Buildroot/buildroot-2026.08.2/output/build/python-contourpy-1.3.3//buildroot-build/cross-compilation.conf",
        buildtype="release",
        cpp_std="c++17",
        debug="False",
        optimization="3",
        vsenv="False",
        b_ndebug="false",
        b_vscrt="from_buildtype",

        # C++ compiler
        compiler_name="gcc",
        compiler_version="13.2.0",
        linker_id="ld.bfd",
        compile_command="/home/mersad/Documents/Embedded-Linux/Buildroot/buildroot-2026.08.2/output/host/bin/aarch64-rpi4-linux-gnu-g++",

        # Host machine
        host_cpu="cortex-a72",
        host_cpu_family="aarch64",
        host_cpu_endian="little",
        host_cpu_system="linux",

        # Build machine, same as host machine if not a cross_build
        build_cpu="x86_64",
        build_cpu_family="x86_64",
        build_cpu_endian="little",
        build_cpu_system="linux",
    )
