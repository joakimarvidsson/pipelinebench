The public delivery repeats a transfer and then corrects its quantity.
Deduplicating by revision fixes that example because both counts happened
at the same time. The incomplete repair still uses the source cutoff for
both warehouses. It misses a receipt when the source counted last and
double-counts a receipt when the destination counted last.

The reference keeps the latest revision of each transfer, including
cancellations. It rebuilds each snapshot from the physical counts so that
a route or time correction also removes the old transfer's effects.
An incremental repair can reverse the previous revision before applying
its replacement. Each side needs its own time comparison in both steps.
