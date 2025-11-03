# S3 Sync Filter contructor

A script to allow the user a more intuitive interface to filesystem filters within the [`aws s3 sync`](https://docs.aws.amazon.com/cli/latest/reference/s3/sync.html) command (`--exclude` and `--include`).

### Motivation

Despite AWS S3 storage having a fully-featured CLI, the `s3 sync` command currently has [distinct limitations](https://docs.aws.amazon.com/cli/latest/reference/s3/#use-of-exclude-and-include-filters), as it does not support regexp patterns, or even full UNIX globbing patterns.

Given that the `sync` command has such distinct differences to the features of the rsync command [(supported by GCP)](https://cloud.google.com/sdk/gcloud/reference/storage/rsync), this repository attempts to alleviate some of the potential headaches of setting up a more granular system backup command with GUI goodness!
