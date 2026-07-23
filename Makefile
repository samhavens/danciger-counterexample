PAPER_TEX := paper/dgk-a5-counterexample.tex
PAPER_NAME := dgk-a5-counterexample
PAPER_TMP := tmp/pdfs
PAPER_OUT := output/pdf

.PHONY: paper clean-paper

paper:
	mkdir -p $(PAPER_TMP) $(PAPER_OUT)
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=$(PAPER_TMP) $(PAPER_TEX)
	cp $(PAPER_TMP)/$(PAPER_NAME).pdf $(PAPER_OUT)/$(PAPER_NAME).pdf

clean-paper:
	latexmk -C -outdir=$(PAPER_TMP) $(PAPER_TEX)
