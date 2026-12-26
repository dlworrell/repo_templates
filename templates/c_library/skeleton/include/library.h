#ifndef {{PROJECT_SLUG_UPPER}}_{{PROJECT_SLUG_UPPER}}_H
#define {{PROJECT_SLUG_UPPER}}_{{PROJECT_SLUG_UPPER}}_H

/* C23 has bool built in. This keeps the header usable from older C. */
#include <stdbool.h>

/*
 * Example function. Replace it with the real interface.
 *
 * Adds left and right. On success, stores the sum in *sum and returns true.
 * Returns false and leaves *sum unchanged when the sum does not fit in an int
 * or when sum is null.
 */
bool {{PROJECT_SLUG}}_add(int left, int right, int *sum);

#endif
