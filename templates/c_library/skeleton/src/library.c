#include <{{PROJECT_SLUG}}/{{PROJECT_SLUG}}.h>

#include <limits.h>

bool {{PROJECT_SLUG}}_add(int left, int right, int *sum)
{
    if (sum == nullptr) {
        return false;
    }
    if ((right > 0 && left > INT_MAX - right)
        || (right < 0 && left < INT_MIN - right)) {
        return false;
    }
    *sum = left + right;
    return true;
}
