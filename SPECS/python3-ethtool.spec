%global pypi_name ethtool

Name:           python3-ethtool
Version:        0.15
Release:        1%{?dist}
Summary:        A utility for managing network interfaces at the Linux kernel level
Summary(ru):    Утилита для управления сетевыми интерфейсами на уровне ядра Linux
License:        GPL-2.0-only
URL:            https://pypi.org/project/ethtool/

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://files.pythonhosted.org/packages/d2/59/2137996ee2da077e9369ac323830938bfc14083049081d89fdd7f3cf20a5/ethtool-0.15.tar.gz

BuildRequires:  asciidoc
BuildRequires:  docbook-xml
BuildRequires:  gcc
BuildRequires:  libnl-devel
BuildRequires:  python3-defusedxml
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  xmlto

Requires:       ethtool
Requires:       libnl

%if 0%{?with_check}
BuildRequires:  ethtool
BuildRequires:  net-tools
%endif

%description
python3-ethtool provides Python 3 bindings and helper utilities for working with network interface
settings via the ethtool interface. It allows applications and scripts to query and modify various
network parameters programmatically.

%description -l ru
python3-ethtool предоставляет Python 3 интерфейс и вспомогательные утилиты для работы с параметрами
сетевых интерфейсов через ethtool. Пакет позволяет программно получать и изменять сетевые настройки,
такие как скорость, дуплекс и другие параметры.

%prep
%autosetup -n %{pypi_name}-%{version}

%build
%py3_build
a2x3 -d manpage -f manpage man/pethtool.8.asciidoc
a2x3 -d manpage -f manpage man/pifconfig.8.asciidoc

%install
python3 setup.py install --skip-build --root %{buildroot}

mkdir -p %{buildroot}%{_sbindir}
mv %{buildroot}{%{_bindir},%{_sbindir}}/pifconfig
mv %{buildroot}{%{_bindir},%{_sbindir}}/pethtool

mkdir -p %{buildroot}%{_mandir}/man8/
cp -p man/*.8 %{buildroot}%{_mandir}/man8/

%check
export PYTHONPATH=%{buildroot}%{python3_sitearch}
LANG=en_US.UTF-8 python3 tests/parse_ifconfig.py -v
LANG=en_US.UTF-8 python3 -m unittest discover -v

%files
%defattr(-,root,root,-)
%license COPYING
%doc README.rst CHANGES.rst
%{_sbindir}/pifconfig
%{_sbindir}/pethtool
%doc %{_mandir}/man8/*
%{python3_sitearch}

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 0.15-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
