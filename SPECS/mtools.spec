Name:           mtools
Version:        4.0.49
Release:        1%{?dist}
Summary:        A collection of tools to work with MS-DOS file systems
Summary(ru):    Набор инструментов для работы с файловыми системами MS-DOS
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/mtools/
Source0:        https://ftp.gnu.org/gnu/mtools/mtools-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/mtools/raw/rawhide/f/mtools-3.9.6-config.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  texinfo

%description
mtools is a collection of utilities to access MS-DOS (FAT) filesystems from Unix-like systems without mounting them. It includes tools such as mcopy, mdir, mformat and others.

%description -l ru
mtools — набор утилит для работы с файловыми системами MS-DOS (FAT) в Unix-подобных системах без монтирования. Включает mcopy, mdir, mformat и другие.

%prep
%setup
%patch0 -p1

%build
autoreconf -fiv
%configure --disable-floppyd
%make_build

%install
%make_install

install -Dpm0644 mtools.conf %{buildroot}%{_sysconfdir}/mtools.conf

# RU: Удаляем floppyd как неиспользуемый компонент.
# EN: Remove floppyd as an unused component.
find %{buildroot} -type f -name "floppyd*" -delete

# RU: dir.gz управляется rpm через filetrigger, в пакет не кладём.
# EN: dir.gz is managed by rpm via filetrigger, do not ship it in the package.
rm -f %{buildroot}%{_infodir}/dir %{buildroot}%{_infodir}/dir.gz

# RU: Сжимаем info-файлы.
# EN: Compress info files.
if [ -d %{buildroot}%{_infodir} ]; then
  find %{buildroot}%{_infodir} -maxdepth 1 -type f -name '*.info*' -exec gzip -9f {} \;
fi

# RU: Совместимое имя man-страницы для конфигурации.
# EN: Compatibility manpage name for the configuration file.
if [ -f %{buildroot}%{_mandir}/man5/mtools.5.gz ]; then
  ln -s mtools.5.gz %{buildroot}%{_mandir}/man5/mtools.conf.5.gz
fi

%files
%license COPYING
%doc README Release.notes
%config(noreplace) %{_sysconfdir}/mtools.conf
%{_bindir}/*
%{_mandir}/*/*
%{_infodir}/mtools.info*.gz

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 4.0.49-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
