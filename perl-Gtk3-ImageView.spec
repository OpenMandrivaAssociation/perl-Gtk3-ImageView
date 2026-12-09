%define	modname	Gtk3-ImageView

Summary:	Image viewer widget for Gtk3
Name:		perl-Gtk3-ImageView
Version:	12
Release:	1
License:	GPL+ or Artistic
Group:		Development/Perl
URL:		https://metacpan.org/dist/Gtk3-ImageView
Source0:	https://cpan.metacpan.org/authors/id/A/AS/ASOKOLOV/%{modname}-%{version}.tar.gz
BuildArch:	noarch
BuildRequires:	make
BuildRequires:	perl-devel
BuildRequires:	perl(Cairo)
BuildRequires:	perl(ExtUtils::MakeMaker)
BuildRequires:	perl(Glib) >= 1.210
BuildRequires:	perl(Glib::Object::Subclass)
BuildRequires:	perl(Gtk3)
BuildRequires:	perl(Readonly)

%description
Gtk3::ImageView is an image viewer widget. gscan2pdf uses it for the
page view, including selecting a region and dragging the image.

Version 12 is the current release. The test suite needs an X display,
so it is not run during the package build.

%prep
%setup -qn %{modname}-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor
%make

%install
%makeinstall_std
find %{buildroot} -name perllocal.pod -delete
find %{buildroot} -name .packlist -delete
find %{buildroot} -depth -type d -empty -delete

%files
%doc Changes README.md LICENSE
%{perl_vendorlib}/Gtk3/ImageView.pm
%{perl_vendorlib}/Gtk3/ImageView
%{_mandir}/man3/*
