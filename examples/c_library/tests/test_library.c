#include <example_library/example_library.h>

#include <limits.h>
#include <stdio.h>

static int failures;

static void check(bool passed, const char *what)
{
    if (!passed) {
        (void)fprintf(stderr, "FAIL: %s\n", what);
        failures++;
    }
}

int main(void)
{
    int sum = 7;

    check(example_library_add(20, 22, &sum) && sum == 42, "adds two numbers");
    check(example_library_add(INT_MAX, INT_MIN, &sum) && sum == -1, "adds the extremes");

    sum = 7;
    check(!example_library_add(INT_MAX, 1, &sum), "refuses a sum that is too large");
    check(!example_library_add(INT_MIN, -1, &sum), "refuses a sum that is too small");
    check(sum == 7, "leaves the result alone after a refusal");
    check(!example_library_add(1, 1, nullptr), "refuses a null result");

    return failures == 0 ? 0 : 1;
}
