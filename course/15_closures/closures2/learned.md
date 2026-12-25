A parameter typed `u64 -> u64` takes behaviour instead of data. The loop and the adding are
written once in `till_total`, and each caller brings its own pricing rule. A closure written at
the call can read the caller's names, such as `off`, which `till_total` itself never sees.
