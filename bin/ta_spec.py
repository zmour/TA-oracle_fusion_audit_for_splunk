"""API description of this add-on, read by ta_core."""
ADDON = "TA-oracle_fusion_audit_for_splunk"
ROOT = "ta_oracle_fusion_audit_for_splunk"
STREAMS = {'oracle_fusion_audit_audit': {'sourcetype': 'oracle:fusion:audit',
                               'spec': {'handler': 'fusion_audit',
                                        'basic': ['username', 'password'],
                                        'url': '{url}/fscmRestApi/fndAuditRESTService/audittrail/getaudithistory',
                                        'time': 'date'}}}
