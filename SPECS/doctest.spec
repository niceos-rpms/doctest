%bcond_without tests

%global debug_package %{nil}

Name:           doctest
Version:        2.4.12
Release:        1%{?dist}
Summary:        Header-only C++ testing framework
Summary(ru):    Header-only C++ фреймворк для тестирования

License:        MIT AND CC-BY-4.0 AND BSL-1.0 AND BSD-3-Clause
URL:            https://github.com/doctest/%{name}
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  git

%description
A fast C++ testing framework (compile-time and runtime) that allows writing
tests directly alongside production code.

%description -l ru
Быстрый C++ фреймворк для тестирования (по времени компиляции и выполнения),
позволяющий писать тесты рядом с продакшн-кодом.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
BuildArch:      noarch
Provides:       %{name}-static = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{name}-devel
Development files for %{name}: headers and CMake package files.

%description -l ru -n %{name}-devel
Файлы разработки для %{name}: заголовки и CMake-файлы пакета.

%prep
%autosetup -p1

%build
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DDOCTEST_WITH_MAIN_IN_STATIC_LIB:BOOL=OFF \
    -DDOCTEST_WITH_TESTS:BOOL=ON

%cmake_build

%install
%cmake_install

%check
%if %{with tests}
%ctest
%endif

%files
%doc README.md CHANGELOG.md CONTRIBUTING.md

%files devel
%license LICENSE.txt
%doc README.md CHANGELOG.md CONTRIBUTING.md
%{_includedir}/%{name}/
%{_libdir}/cmake/%{name}/

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.4.12-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
