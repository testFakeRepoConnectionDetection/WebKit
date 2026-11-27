# Copyright (C) 2026 Apple Inc. All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met: see the LICENSE file in the root of the repository.

"""JscStressRunsListen helpers."""

# MQ queue this listener consumes jsc stress runs from.
LISTEN_TARGET = "SAFARI_CI.JSC_STRESS_RUNS.REQUEST"


def run(payload):
    return listen_on_queue(LISTEN_TARGET, payload)
