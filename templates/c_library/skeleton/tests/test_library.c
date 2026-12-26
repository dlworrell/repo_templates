#include <{{PROJECT_SLUG}}/{{PROJECT_SLUG}}.h>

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

    check({{PROJECT_SLUG}}_add(20, 22, &sum) && sum == 42, "adds two numbers");
    check({{PROJECT_SLUG}}_add(INT_MAX, INT_MIN, &sum) && sum == -1, "adds the extremes");

    sum = 7;
    check(!{{PROJECT_SLUG}}_add(INT_MAX, 1, &sum), "refuses a sum that is too large");
    check(!{{PROJECT_SLUG}}_add(INT_MIN, -1, &sum), "refuses a sum that is too small");
    check(sum == 7, "leaves the result alone after a refusal");
    check(!{{PROJECT_SLUG}}_add(1, 1, nullptr), "refuses a null result");

    return failures == 0 ? 0 : 1;
}
