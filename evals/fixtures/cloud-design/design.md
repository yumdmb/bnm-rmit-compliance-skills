# Design: move payments core to public cloud

Status: draft

1. The bank will move its interbank payments engine (a critical system) from its own data centre to one public cloud region in Singapore. This is the bank's first use of public cloud.
2. A new AI model will score each payment for fraud. The model blocks payments with no human review.
3. The database uses encryption keys created and managed by the cloud provider.
4. Nightly backups go to a storage bucket in the same account.
5. Target recovery time is 6 hours.
6. Go-live is planned for March 2027. Staff will plan the exit strategy after go-live.
