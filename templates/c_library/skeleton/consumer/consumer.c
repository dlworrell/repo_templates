/* Built against an installed copy, never against the source tree. */
#include <{{PROJECT_SLUG}}/{{PROJECT_SLUG}}.h>

int main(void)
{
    int sum = 0;

    return {{PROJECT_SLUG}}_add(2, 3, &sum) && sum == 5 ? 0 : 1;
}
