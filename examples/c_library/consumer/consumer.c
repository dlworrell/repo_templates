/* Built against an installed copy, never against the source tree. */
#include <example_library/example_library.h>

int main(void)
{
    int sum = 0;

    return example_library_add(2, 3, &sum) && sum == 5 ? 0 : 1;
}
