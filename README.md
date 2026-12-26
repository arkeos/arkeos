<picture>
  <source media="(max-width: 600px)" srcset="perfil/terminal-mobile.svg">
  <img src="perfil/terminal.svg" width="100%" alt="Terminal window with a map of Europe drawn in characters and a summary of the profile: António makes small tools for real problems, free and open source.">
</picture>

# Hi, I'm António

I like making small tools that solve a real problem. Two of them begin with something most researchers have: a folder full of articles in PDF. One puts the folder in order. The other shows, on a map, where the articles come from and how their authors' institutions are connected. The third begins with old maps that libraries have put online, and brings them into QGIS.

I work on them in my free time, for the pleasure of it. They are free and open source, so use them, change them, and tell me what doesn't work.

*Olá, sou o António. Gosto de fazer pequenas ferramentas que resolvem um problema concreto. Duas partem de algo que quase todos os investigadores têm: uma pasta cheia de artigos em PDF. Uma arruma a pasta. A outra mostra, num mapa, de onde vêm os artigos e como se ligam as instituições dos autores. A terceira parte dos mapas antigos que as bibliotecas puseram em linha e leva-os para o QGIS.*

*Trabalho nelas nos tempos livres, por gosto. São gratuitas e de código aberto: usa-as, altera-as e diz-me o que não funciona.*

| | Use it to | Runs on |
|---|---|---|
| [**Organizador de Artigos**](https://github.com/arkeos/organizador-de-artigos) | Sort the articles by topic and export the references | Windows 10 and 11 |
| [**Scholar Atlas**](https://github.com/arkeos/Scholar-Atlas) | See on a map where the authors' institutions are and how they are linked | QGIS 3.22 or later |
| [**IIIF Maps**](https://github.com/arkeos/iiif_maps) (prototype) | Open digitised maps from libraries and georeference them | QGIS 3.28 or later |

All three work in Portuguese and English. Organizador de Artigos and Scholar Atlas also work in French.

## Organizador de Artigos

[![Organizador de Artigos: topics on the left, articles in the middle, PDF preview on the right](https://raw.githubusercontent.com/arkeos/organizador-de-artigos/HEAD/docs/screenshot.png)](https://github.com/arkeos/organizador-de-artigos)

- Groups the articles by topic and previews each one
- Completes the references with data from CrossRef
- Exports to RIS, BibTeX and CSL-JSON, for EndNote, Zotero and Mendeley
- Reads scanned PDFs (OCR) and searches the full text
- Finds duplicates and keeps your notes and tags

[Download](https://github.com/arkeos/organizador-de-artigos/releases) (test versions) · [Documentation, in Portuguese](https://github.com/arkeos/organizador-de-artigos#readme)

## Scholar Atlas

[![Scholar Atlas results window, with the status of each PDF](https://raw.githubusercontent.com/arkeos/Scholar-Atlas/HEAD/docs/janela_resultados_en.png)](https://github.com/arkeos/Scholar-Atlas)

- Identifies each article in [OpenAlex](https://openalex.org) by its DOI or title
- Links institutions by co-authorship and by thematic similarity
- Exports the graphs to GraphML, for Gephi, Cytoscape or networkx

[Download](https://github.com/arkeos/Scholar-Atlas/releases/latest) · Documentation: [English](https://github.com/arkeos/Scholar-Atlas/blob/HEAD/scholar_atlas/README.en.md), [Português](https://github.com/arkeos/Scholar-Atlas/blob/HEAD/scholar_atlas/README.md), [Français](https://github.com/arkeos/Scholar-Atlas/blob/HEAD/scholar_atlas/README.fr.md)

## IIIF Maps

A prototype, still changing.

- Opens maps that digital libraries publish with [IIIF](https://iiif.io), from the address of the map or of a whole collection
- Finds maps that someone has already georeferenced in [Allmaps](https://allmaps.org) and adds them to the project
- Takes control points from Allmaps to the QGIS Georeferencer, and exports yours as a IIIF Georeference Annotation

[Code](https://github.com/arkeos/iiif_maps) · [Documentation, in English](https://github.com/arkeos/iiif_maps/blob/HEAD/iiif_maps/README.md)

## Say hello

Found a bug, have an idea, or just want to tell me how you use them? Write to me in the issues of [Organizador de Artigos](https://github.com/arkeos/organizador-de-artigos/issues), [Scholar Atlas](https://github.com/arkeos/Scholar-Atlas/issues) or [IIIF Maps](https://github.com/arkeos/iiif_maps/issues), in Portuguese, English or French.
