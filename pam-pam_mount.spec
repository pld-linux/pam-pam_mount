%define		modulename pam_mount
Summary:	A PAM module that can mount remote volumes for a user session
Summary(pl.UTF-8):	Moduł PAM, pozwalający montować zdalne zasoby na czas sesji użytkownika
Name:		pam-%{modulename}
Version:	2.23
Release:	1
License:	LGPL v2.1+ (library and PAM module), GPL v3+ (tools)
Group:		Base
Source0:	https://inai.de/files/pam_mount/%{modulename}-%{version}.tar.zst
# Source0-md5:	74472667f9abd1b539edde0eb628ea03
Source1:	%{name}.tmpfiles
URL:		https://inai.de/projects/pam_mount/
BuildRequires:	autoconf >= 2.59
BuildRequires:	automake
BuildRequires:	cryptsetup-devel >= 1.1.2
BuildRequires:	libHX-devel >= 4.28
BuildRequires:	libmount-devel >= 2.20
BuildRequires:	libtool >= 2:2
BuildRequires:	libxml2-devel >= 1:2.6
BuildRequires:	openssl-devel >= 0.9.8
BuildRequires:	pam-devel
BuildRequires:	pcre2-8-devel
BuildRequires:	pkgconfig
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz >= 1:4.999.7
Requires:	libcryptmount%{?_isa} = %{version}-%{release}
Requires:	libmount%{?_isa} >= 2.20
Requires:	libxml2%{?_isa} >= 1:2.6
Obsoletes:	pam_mount < 0.5.17
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This module is aimed to environments with central file servers that a
user wishes to mount on login and unmount on logout. The module also
supports mounting local filesystems of any kind the normal mount
utility supports, with extra code to make sure certain volumes are set
up properly because often they need more than just a mount call, such
as encrypted volumes. This includes SMB/CIFS, FUSE, dm-crypt and LUKS.
 - Users can define their own list of volumes
 - The user needs to type the password just once (at login)
 - The mouting process is transparent to the users
 - No stored passwords
 - The volumes are unmounted on logout, freeing system resources and
   not leaving data exposed.

%description -l pl.UTF-8
Przeznaczeniem tego modułu są środowiska z centralnymi serwerami
plików, które użytkownik może chcieć montować przy logowaniu i
odmontowywać przy wylogowaniu. Moduł obsługuje też montowanie
lokalnych systemów plików dowolnego rodzaju, obsługiwanych przez
zwykłe narzędzie mount, z dodatkowym kodem zapewniającym, że wolumeny
zostaną właściwie skonfigurowane, gdy wymagają czegoś więcej niż
wywyłanie mount, jak na przykład wolumeny zaszyfrowane. Obejmuje
to SMB/CIFS, FUSE, dm-crypt i LUKS.
 - każdy użytkownik może definiować swoją listę wolumenów
 - użytkownik musi wpisać swoje hasło tylko raz (przy logowaniu)
 - proces montowania jest niewidzialny dla użytkownika
 - nie ma zapisanych haseł
 - katalogi są odmontowywane podczas wylogowania, co zwalnia zasoby i
   nie pozostawia dostępnych danych.

%package -n libcryptmount
Summary:	libcryptmount library
Summary(pl.UTF-8):	Biblioteka libcryptmount
Group:		Libraries
Requires:	cryptsetup-libs%{?_isa} >= 1.1.2
Requires:	libHX%{?_isa} >= 4.28

%description -n libcryptmount
libcryptmount library.

%description -n libcryptmount -l pl.UTF-8
Biblioteka libcryptmount

%package -n libcryptmount-devel
Summary:	Header files for libcryptmount library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libcryptmount
Group:		Development/Libraries
Requires:	libcryptmount%{?_isa} = %{version}-%{release}
Requires:	libHX-devel%{?_isa} >= 4.28

%description -n libcryptmount-devel
Header files for libcryptmount library.

%description -n libcryptmount-devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libcryptmount.

%prep
%setup -q -n %{modulename}-%{version}

%build
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	--with-rundir=/var/run \
	--with-slibdir=/%{_lib}
%{__make}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{/etc/security,/var/run/pam_mount,%{_bindir}} \
	$RPM_BUILD_ROOT%{systemdtmpfilesdir}

%{__make} -j1 install \
	moduledir=/%{_lib}/security \
	DESTDIR=$RPM_BUILD_ROOT

cp -a config/pam_mount.conf.xml $RPM_BUILD_ROOT/etc/security
ln -sf /sbin/mount.crypt $RPM_BUILD_ROOT%{_bindir}/mount.crypt

cp -p %{SOURCE1} $RPM_BUILD_ROOT%{systemdtmpfilesdir}/pam_mount.conf

%{__rm} $RPM_BUILD_ROOT%{_libdir}/libcryptmount.la

%clean
rm -rf $RPM_BUILD_ROOT

%post   -n libcryptmount -p /sbin/ldconfig
%postun -n libcryptmount -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc doc/{bugs.rst,faq.txt,news.rst,options.txt,todo.txt}
/%{_lib}/security/pam_mount.so
%config(noreplace) %verify(not md5 mtime size) /etc/security/pam_mount.conf.xml
%attr(755,root,root) %{_bindir}/mount.crypt
%attr(755,root,root) %{_sbindir}/mount.crypt
%attr(755,root,root) %{_sbindir}/mount.crypt_LUKS
%attr(755,root,root) %{_sbindir}/mount.crypto_LUKS
%attr(755,root,root) %{_sbindir}/pmt-ehd
%attr(755,root,root) %{_sbindir}/pmvarrun
%attr(755,root,root) %{_sbindir}/umount.crypt
%attr(755,root,root) %{_sbindir}/umount.crypt_LUKS
%attr(755,root,root) %{_sbindir}/umount.crypto_LUKS
%dir /var/run/pam_mount
%{systemdtmpfilesdir}/pam_mount.conf
%{_mandir}/man5/pam_mount.conf.5*
%{_mandir}/man8/mount.crypt.8*
%{_mandir}/man8/mount.crypt_LUKS.8*
%{_mandir}/man8/mount.crypto_LUKS.8*
%{_mandir}/man8/pam_mount.8*
%{_mandir}/man8/pmt-ehd.8*
%{_mandir}/man8/pmvarrun.8*
%{_mandir}/man8/umount.crypt.8*
%{_mandir}/man8/umount.crypt_LUKS.8*
%{_mandir}/man8/umount.crypto_LUKS.8*

# TODO: for --with-selinux
#   /etc/selinux/strict/src/policy/file_contexts/misc/pam_mount.fc
#   /etc/selinux/strict/src/policy/macros/pam_mount_macros.te

%files -n libcryptmount
%defattr(644,root,root,755)
%{_libdir}/libcryptmount.so.*.*.*
%ghost %{_libdir}/libcryptmount.so.0

%files -n libcryptmount-devel
%defattr(644,root,root,755)
%{_libdir}/libcryptmount.so
%{_includedir}/libcryptmount.h
%{_pkgconfigdir}/libcryptmount.pc
