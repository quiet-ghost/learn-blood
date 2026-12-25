`write` replaces the whole file, so each guest wiped out the ones before. Adding means
keeping what was there. Only a missing file should count as empty: `??` on a read also
swallows a damaged one, and the next write erases it for good.
