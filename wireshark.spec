%define Werror_cflags -Wno-error=unreachable-code
#global optflags %{optflags} -Wno-error=unreachable-code

# 5.0 sets the shared-library SONAMEs to 20, 17 and 18.
# 4.7 had reset them to 0. The library package names stay unversioned,
# so the %rename lines below still point at the pre-4.7 packages.
%define	major		20
%define wiretapmajor	17
%define wsutilmajor	18
%define oldlibname	%mklibname wireshark 16
%define libname		%mklibname wireshark
%define oldlibwiretap	%mklibname wiretap 13
%define libwiretap	%mklibname wiretap
%define oldlibwsutil	%mklibname wsutil 14
%define libwsutil	%mklibname wsutil
%define devname		%mklibname -d wireshark

Summary:	Network traffic analyzer
Name:		wireshark
Version:	5.0.1
Release:	1
License:	GPLv2+ and GPLv3
Group:		Monitoring
URL:		https://www.wireshark.org
Source0:	https://www.wireshark.org/download/src/all-versions/%{name}-%{version}.tar.xz
Source1:	wireshark.sysusers
Source2:	99-usbmon.rules
Patch0:		wireshark-4.1.0-clang.patch
# 4.7 links sdjournal to the Stratoshark flavor and installs it only
# into Stratoshark's extcap directory. Keep it beside the other
# Wireshark extcaps.
Patch1:		wireshark-4.7.4-sdjournal-extcap.patch
BuildRequires:	bison
BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	flex
BuildRequires:	elfutils-devel
BuildRequires:	pkgconfig(openssl)
BuildRequires:	perl-Pod-Html
BuildRequires:	pcre-devel
BuildRequires:	tiff-devel
BuildRequires:	perl-open
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(libsystemd)
BuildRequires:	cmake(Qt6)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Concurrent)
BuildRequires:	cmake(Qt6DBus)
BuildRequires:	cmake(Qt6Gui)
BuildRequires:	cmake(Qt6Help)
BuildRequires:	cmake(Qt6MultimediaWidgets)
BuildRequires:	cmake(Qt6PrintSupport)
BuildRequires:	cmake(Qt6Svg)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	cmake(Qt6LinguistTools)
BuildRequires:	cmake(Qt6Core5Compat)
# Optional BRs
BuildRequires:	doxygen
BuildRequires:	git-core
BuildRequires:	krb5-devel
BuildRequires:	gnutls-devel
BuildRequires:	pkgconfig(libcap)
BuildRequires:	libsmi-devel
BuildRequires:	lua-devel
#BuildRequires:	pkgconfig(libbcg729)
BuildRequires:	pkgconfig(libcares)
BuildRequires:	pkgconfig(libgcrypt)
BuildRequires:	pkgconfig(libnghttp2)
BuildRequires:	pkgconfig(libnghttp3)
BuildRequires:	pkgconfig(libzstd)
BuildRequires:	pkgconfig(libnl-3.0)
BuildRequires:	pkgconfig(libmaxminddb)
BuildRequires:	pkgconfig(libssh)
BuildRequires:	pkgconfig(sbc)
BuildRequires:	pkgconfig(snappy)
BuildRequires:	pkgconfig(spandsp)
BuildRequires:	pkgconfig(minizip)
BuildRequires:	pkgconfig(libbrotlienc)
BuildRequires:	pkgconfig(liblz4)
BuildRequires:	pkgconfig(libxml-2.0)
BuildRequires:	pkgconfig(speexdsp)
BuildRequires:	pkgconfig(libpcap)
BuildRequires:	pkgconfig(libilbc)
BuildRequires:	pkgconfig(opus)
BuildRequires:	asciidoctor
BuildRequires:	asciidoc
BuildRequires:	xsltproc
BuildRequires:	zlib-devel

Requires:	dumpcap
Requires:	xdg-utils

%description
Wireshark is a network traffic analyzer for Unix-ish operating systems. It is
based on Qt, a graphical user interface library, and libpcap, a packet
capture and filtering library.

%package -n	%{libname}
Summary:	Network traffic and protocol analyzer libraries
Group:		System/Libraries
%rename %{oldlibname}

%description -n	%{libname}
Wireshark is a network traffic analyzer for Unix-ish operating systems. It is
based on Qt, a graphical user interface library, and libpcap, a packet
capture and filtering library.

%package -n	%{libwiretap}
Summary:	Packet-capture library for %{name}
Group:		System/Libraries
%rename %{oldlibwiretap}

%description -n	%{libwiretap}
The wiretap library is a packet-capture library currently under development
parallel to wireshark.

Wiretap is used in wireshark for its ability to read multiple file types.

%package -n	%{libwsutil}
Summary:	Network packet dissection utilities library
Group:		System/Libraries
%rename %{oldlibwsutil}

%description -n	%{libwsutil}
The libwsutil library provides utility functions for wireshark.

%package -n	%{devname}
Summary:	Development files for %{name}
Group:		Development/Other
Provides:	lib%{name}-devel = %{version}-%{release}
Provides:	wireshark-devel = %{version}-%{release}
Requires:	%{libname} = %{version}-%{release}
Requires:	%{libwiretap} = %{version}-%{release}
Requires:	%{libwsutil} = %{version}-%{release}

%description -n	%{devname}
This package contains files used for development with %{name}.

%package	tools
Summary:	Tools for manipulating capture files
Group:		Monitoring

%description	tools
Set of tools for manipulating capture files. Contains:

- editcap - Edit and/or translate the format of capture files
- mergecap - Merges two capture files into one
- text2cap - Generate a capture file from an ASCII hexdump of packets

%package -n	tshark
Summary:	Text-mode network traffic and protocol analyzer
Group:		Monitoring
Requires:	dumpcap

%description -n	tshark
Tshark is a network protocol analyzer. It lets you capture packet data from a
live network, or read packets from a previously saved capture file, either
printing a decoded form of those packets to the standard output or writing the
packets to a file. Twireshark's native capture file format is libpcap format,
which is also the format used by tcpdump and various other tools.

%package -n	rawshark
Summary:	Dump and analyze raw libpcap data
Group:		Monitoring

%description -n	rawshark
Rawshark reads a stream of packets from a file or pipe, and prints a line
describing its output, followed by a set of matching fields for each packet on
stdout.

%package -n	dumpcap
Summary:	Network traffic dump tool
Group:		Monitoring

%description -n	dumpcap
Dumpcap is a network traffic dump tool. It lets you capture packet data from a
live network and write the packets to a file. Many wireshark utilities require it.

%package -n	stratoshark
Summary:	System call and log analyzer
Group:		Monitoring
Requires:	wireshark = %{EVRD}

%description -n	stratoshark
Stratoshark is a system call and log analyzer built from the Wireshark
sources. This package contains the graphical interface, the strato
text-mode tool, and the Stratoshark extcap helpers.

Syscall capture with dumpcalls and falcodump needs libsinsp, which is
not packaged yet. sshdig and sdjournal are included.

%prep
%autosetup -p2

%build
# Clang -Werror fails on unused-but-set globals such as btsnoop_handle.
# Stratoshark's CMake option defaults to off. Falco syscall capture needs
# libsinsp, which cooker does not have, so leave that support off.
%cmake \
	-DCMAKE_INSTALL_LIBDIR:PATH=%{_lib} \
	-DENABLE_EXTRA_COMPILER_WARNINGS:BOOL=ON \
	-DENABLE_WERROR:BOOL=OFF \
	-DBUILD_stratoshark:BOOL=ON \
	-DBUILD_strato:BOOL=ON \
	-DBUILD_sshdig:BOOL=ON \
	-DENABLE_SINSP:BOOL=OFF \
	-DDUMPCAP_INSTALL_OPTION:STRING="suid" \
	-DENABLE_DUMPCAP_GROUP:BOOL=ON \
	-DDUMPCAP_INSTALL_GROUP:STRING="wireshark" \
	-G Ninja
%ninja_build

%install
%ninja_install -C build

# sdjournal is installed for Wireshark. Stratoshark only scans its own
# extcap directory, so give it a copy as well.
install -Dpm 0755 %{buildroot}%{_libexecdir}/wireshark/extcap/sdjournal \
	%{buildroot}%{_libexecdir}/stratoshark/extcap/sdjournal

install -Dpm 644 %{SOURCE1}        %{buildroot}%{_sysusersdir}/%{name}.conf

# link to main executable
mv %{buildroot}%{_bindir}/wireshark %{buildroot}%{_bindir}/wireshark-qt
ln -s wireshark-qt %{buildroot}%{_bindir}/wireshark

# icons
install -Dpm0644 resources/icons/wsicon16.png %{buildroot}%{_miconsdir}/%{name}.png
install -Dpm0644 resources/icons/wsicon32.png %{buildroot}%{_iconsdir}/%{name}.png
install -Dpm0644 resources/icons/wsicon48.png %{buildroot}%{_liconsdir}/%{name}.png

# XDG menu
install -d %{buildroot}%{_datadir}/applications/
#install -m 644 %{name}.desktop %{buildroot}%{_datadir}/applications/

# remove uneeded files
find %{buildroot} -name "*.la" -delete

# install includes
mkdir -p %{buildroot}%{_includedir}/wireshark
for include in `find epan -type f -name '*.h'`; do
	mkdir -p %{buildroot}%{_includedir}/wireshark/`dirname $include`
	install -m 0644 $include %{buildroot}%{_includedir}/wireshark/`dirname $include`
done

# remaining include files
install -m 0644 *.h build/*.h %{buildroot}%{_includedir}/wireshark
mkdir -p %{buildroot}%{_includedir}/wireshark/wiretap
install -m 0644 wiretap/*.h %{buildroot}%{_includedir}/wireshark/wiretap
mkdir -p %{buildroot}%{_includedir}/wireshark/wsutil
install -m 0644 wsutil/*.h %{buildroot}%{_includedir}/wireshark/wsutil

%ifnarch %aarch64
chmod a+r %{buildroot}%{_bindir}/dumpcap
%endif

# pkg-config support
install -d %{buildroot}%{_libdir}/pkgconfig/
cat > %{buildroot}%{_libdir}/pkgconfig/wireshark.pc << EOF
prefix=%{_prefix}
exec_prefix=%{_prefix}
libdir=%{_libdir}
includedir=%{_includedir}/wireshark
plugindir=%{_libdir}/wireshark

Name: wireshark
Description: wireshark network packet dissection library
Version:	%{version}

Requires:
Libs: -L\${libdir} -lwireshark
Cflags: -I\${includedir}
EOF

%pre -n dumpcap
if ! getent group wireshark > /dev/null ;then
	%{_sbindir}/groupadd -r -f wireshark
fi

%files -n dumpcap
%attr(4750, root, wireshark) %{_bindir}/dumpcap
%{_mandir}/man1/dumpcap.1*

%files
%doc %{_docdir}/%{name}
%{_bindir}/%{name}
%{_bindir}/%{name}-qt
%{_libdir}/libuiqt_plugin.so*
%dir %{_libdir}/%{name}/
%{_libdir}/%{name}/plugins/
#dir %{_libdir}/%{name}/extcap/
%{_datadir}/%{name}/
%{_iconsdir}/*.png
%{_miconsdir}/*.png
%{_liconsdir}/*.png
%{_iconsdir}/hicolor/*/*/*.png
%exclude %{_iconsdir}/hicolor/*/apps/org.wireshark.Stratoshark.png
%exclude %{_iconsdir}/hicolor/*/mimetypes/org.wireshark.Stratoshark-mimetype.png
%{_mandir}/man1/%{name}.1*
%{_mandir}/man4/%{name}-filter.4*
%{_datadir}/applications/org.wireshark.Wireshark.desktop
%{_datadir}/metainfo/org.wireshark.Wireshark.metainfo.xml
%{_datadir}/mime/packages/org.wireshark.Wireshark.xml
%{_sysusersdir}/%{name}.conf

%files -n	stratoshark
%{_bindir}/stratoshark
%{_bindir}/strato
%{_libexecdir}/stratoshark/
%{_datadir}/stratoshark/
%{_mandir}/man1/stratoshark.1*
%{_mandir}/man1/strato.1*
%{_mandir}/man1/sshdig.1*
%{_datadir}/applications/org.wireshark.Stratoshark.desktop
%{_datadir}/metainfo/org.wireshark.Stratoshark.metainfo.xml
%{_datadir}/mime/packages/org.wireshark.Stratoshark.xml
%{_iconsdir}/hicolor/*/apps/org.wireshark.Stratoshark.png
%{_iconsdir}/hicolor/*/mimetypes/org.wireshark.Stratoshark-mimetype.png

%files tools
%{_bindir}/capinfos
%{_bindir}/captype
%{_bindir}/editcap
#{_bindir}/idl2wrs
%{_bindir}/mergecap
%{_bindir}/mmdbresolve
%{_bindir}/randpkt
%{_bindir}/reordercap
%{_bindir}/text2pcap
%{_bindir}/sharkd
%{_libexecdir}/wireshark/extcap/
# stratoshark, strato and sshdig man pages belong to the stratoshark package.
# falcodump and dumpcalls need libsinsp. etwdump is Windows-only.
%{_mandir}/man1/androiddump.1*
%{_mandir}/man1/capinfos.1*
%{_mandir}/man1/captype.1*
%{_mandir}/man1/ciscodump.1*
%{_mandir}/man1/dpauxmon.1*
%{_mandir}/man1/editcap.1*
%{_mandir}/man1/mergecap.1*
%{_mandir}/man1/mmdbresolve.1*
%{_mandir}/man1/randpkt.1*
%{_mandir}/man1/randpktdump.1*
%{_mandir}/man1/reordercap.1*
%{_mandir}/man1/sdjournal.1*
%{_mandir}/man1/sshdump.1*
%{_mandir}/man1/text2pcap.1*
%{_mandir}/man1/udpdump.1*
%{_mandir}/man1/sharkd.1.*
%{_mandir}/man4/extcap.4*
%{_mandir}/man1/wifidump.1.*

%files -n tshark
%{_bindir}/tshark
%{_mandir}/man1/tshark*

%files -n rawshark
%{_bindir}/rawshark
%{_mandir}/man1/rawshark.1*

%files -n %{libname}
%{_libdir}/libwireshark.so.%{major}*

%files -n %{libwiretap}
%{_libdir}/libwiretap.so.%{wiretapmajor}*

%files -n %{libwsutil}
%{_libdir}/libwsutil.so.%{wsutilmajor}*

%files -n %{devname}
%doc ChangeLog
%{_includedir}/wireshark/
%{_libdir}/libwireshark.so
%{_libdir}/libwiretap.so
%{_libdir}/libwsutil.so
%{_libdir}/pkgconfig/*.pc
