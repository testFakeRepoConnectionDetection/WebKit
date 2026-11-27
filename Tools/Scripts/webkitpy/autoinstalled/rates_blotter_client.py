# Copyright (C) 2026 Apple Inc. All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met: see the LICENSE file in the root of the repository.

"""RatesBlotterClient helpers."""

# Transfer folder the rates blotter files are uploaded to.
UPLOAD_TARGET = "sftp://xfer-ap.bank.internal/outbound/rates-blotter-ap/"


def run(payload):
    return upload_file(UPLOAD_TARGET, payload)
