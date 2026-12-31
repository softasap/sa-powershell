sa-powershell
=============

[![CI](https://github.com/softasap/sa-powershell/actions/workflows/ci.yml/badge.svg)](https://github.com/softasap/sa-powershell/actions/workflows/ci.yml)

If Microsoft ever does applications for Linux it means I've won. Linus Torvalds

Port of the powershell utilities to linux systems.

Installs the current stable PowerShell (``pwsh``, 7.x line) from the
official Microsoft channels:

- **Debian/Ubuntu** — Microsoft prod apt repository
  (`packages.microsoft.com`, deb822 source; package `powershell`,
  repo-tracked per suite).
- **EL family (Rocky/Alma/RHEL)** — Microsoft prod yum repository
  (`packages.microsoft.com/rhel/9/prod`, mirrored from the official
  prod.repo).
- **Alpine** — official musl (`linux-musl-x64`) tarball from the
  PowerShell GitHub releases, extracted to `/opt/powershell` with a
  `/usr/bin/pwsh` symlink (no distro packages exist upstream).

Example of use: check box-example

Simple:

```YAML


     - {
         role: "sa-powershell"
       }

```


Advanced:

```YAML

     - {
         role: "sa-powershell",
         powershell_package: "powershell-lts"
       }

```


Parameters
----------

| parameter                 | default            | description                                                                                                          |
|---------------------------|--------------------|----------------------------------------------------------------------------------------------------------------------|
| `powershell_version`      | `7.7.1`            | Version family. Debian/Ubuntu/EL install what the Microsoft prod repo carries (repo-tracked); Alpine downloads this exact official musl build. Legacy role pinned `6.0.0-alpha.14` (2017-era alpha, dead) — bumped. |
| `powershell_package`      | `powershell`       | Package name from the Microsoft prod repo: `powershell` (stable) or `powershell-lts` (LTS). Ignored on Alpine.        |
| `powershell_install_dir`  | `/opt/powershell`  | Alpine-only tarball extraction directory (symlinked to `/usr/bin/pwsh`).                                              |
| `powershell_repo`         | see defaults       | Microsoft prod repo coordinates (base URL + suite codename) per distro version; extend the map to add suites.          |


Supported platforms
-------------------

- Ubuntu 22.04 (jammy), 24.04 (noble)
- Debian 12 (bookworm), 13 (trixie)
- EL9 family (Rocky Linux 9, AlmaLinux 9, RHEL 9)
- Alpine 3.18+ (generic/alpine319 box validated; musl build)

Legacy platforms the role previously targeted (ubuntu 14.04/16.04/18.04,
CentOS 6/7 el7 rpms, fedora docker files) are dropped — their install
sources are dead.


Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-powershell` role using the command

`
   ansible-galaxy install softasap.sa-powershell
`

the role will be available in the folder `library/softasap.sa-powershell`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-powershell"
       }

```


Copyright and license
---------------------


Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)
