%global tl_name luahbtex
%global tl_revision 77830

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	LuaTeX with HarfBuzz library for glyph shaping
Group:		Publishing
URL:		https://www.ctan.org/pkg/luahbtex
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luahbtex.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luahbtex.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(cm)
Requires:	texlive(etex)
Requires:	texlive(hyph-utf8)
Requires:	texlive(hyphen-base)
Requires:	texlive(knuth-lib)
Requires:	texlive(luahbtex.bin)
Requires:	texlive(luatex)
Requires:	texlive(plain)
Requires:	texlive(tex-ini-files)
Requires:	texlive(unicode-data)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
LuaTeX with HarfBuzz library for glyph shaping

