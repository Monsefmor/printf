# S76b amendment (written after S76 FAILED, before running S76b)
S76 flaw: its label counted TIME outcomes (57% of rows) as not-WIN, so the model learned whether price
moves 20 pips at all (top features: ATR, time of day; AUC 0.75) instead of WHICH WAY it moves first.
S76b: identical to S76 except the model is fit only on rows whose label is WIN or LOSS (y = WIN), i.e. it learns the
direction of the first 20-pip move; selection, threshold choice, test and PASS rule unchanged (time rows that are
selected in the test still count with their pips). This is the last variant of this study; no further tuning.
