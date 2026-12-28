# License for LOCUS text

The city and county code text in each `laws/city-code-locus/` and `laws/county-code-locus/` folder comes
from LOCUS v1.1, the Local Ordinance Corpus for the United States, released at https://huggingface.co/datasets/LocalLaws/LOCUS-v1
under the Creative Commons Attribution-NonCommercial 4.0 International license (CC BY-NC 4.0):
https://creativecommons.org/licenses/by-nc/4.0/

You may copy and adapt it for non-commercial purposes if you credit LOCUS, link the license and say
what you changed. This is what we changed. We put each code in its own folder, cut into one file per chapter, with
an id line and a heading for each section and our own place ids. We added a guide written by AI (chapter names,
one-line summaries, topics and quick answers). The section text is unchanged.

The ordinances themselves are public domain: government edicts carry no copyright (Georgia v.
Public.Resource.Org, 590 U.S. 255 (2020)). The license covers LOCUS's collection, OCR, segmentation
and labels.

LOCUS's copies often began with a code publisher, such as Municode, General Code (eCode360) or American Legal. Some
chapters still show that publisher's copyright notice on its own headings, notes or index. We left those notices in
place, and we claim no rights in that material. If something here is yours and shouldn't be, open an issue at
https://github.com/politics-dev/politics.dev/issues and a maintainer will look at it.

Cite:

    Peskoff, D., Barrow, J., Vu, C., and Davenport, D. (2026). Freeing the Law with LOCUS: A Local
    Ordinance Corpus for the United States. arXiv:2606.19334.
