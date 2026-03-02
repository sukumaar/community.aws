#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright (c) 2017 Ansible Project
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

DOCUMENTATION = r"""
---
module: elasticache_replication_group
version_added: 1.0.0
short_description: Manage Amazon ElastiCache replication groups (Redis/Valkey)
description:
  - Create, modify (non‑destructive), or delete an Amazon ElastiCache replication group.
  - Returns information about the specified replication group.
  - Note that C(state=rebooted) is not supported for replication groups and will fail.
author:
  - "Sukumaar (@sukumaar)"
options:
  state:
    description:
      - Target state of the replication group.
      - C(present) ensures the replication group exists and is configured as requested.
      - C(absent) deletes the replication group (optionally keeping the primary or taking a final snapshot).
      - C(rebooted) will reboot the cluster, resulting in a momentary outage.
    choices: ['present', 'absent', 'rebooted']
    required: true
    type: str
  name:
    description:
      - The replication group identifier (ReplicationGroupId).
    required: true
    type: str

  description:
    description:
      - A user-provided description for the replication group.
    required: true
    type: str

  engine:
    description:
      - Cache engine to use for the replication group.
      - Supported values are C(valkey) and C(redis).
    type: str
    choices: [valkey, redis]
    default: valkey
  engine_version:
    description:
      - The engine version for the replication group (e.g. C(7.1)).
    type: str
    default: ''
  node_type:
    description:
      - Node instance class (compute and memory) for the replication group.
      - Example C(cache.t3.small).
    type: str
    default: cache.t2.small
  num_cache_clusters:
    description:
      - Total number of cache nodes for C(cluster_mode=disabled) (primary + replicas).
      - Mutually exclusive with C(num_node_groups) and C(replicas_per_node_group).
    type: int
  port:
    description:
      - Port number on which nodes accept connections.
    type: int
    default: 6379
  cache_parameter_group:
    description:
      - Name of the cache parameter group to associate with the replication group.
      - If omitted, the engine default parameter group is used.
    type: str
    aliases: [parameter_group]
    default: ''
  cache_subnet_group:
    description:
      - Name of the cache subnet group to associate (use when deploying into a VPC).
    type: str
    default: ''
  cache_security_groups:
    description:
      - List of cache security group names to associate.
      - Not used for VPC deployments; for VPC use C(security_group_ids).
    type: list
    elements: str
    default: []
  security_group_ids:
    description:
      - List of VPC security group IDs to associate with the replication group.
    type: list
    elements: str
    default: []
  multi_az_enabled:
    description:
      - Whether to enable Multi-AZ for automatic failover across Availability Zones.
    type: bool
    default: false
  transit_encryption_enabled:
    description:
      - Enable in-transit encryption (TLS).
    type: bool
    default: false
  replicas_per_node_group:
    description:
      - Number of replicas per node group (shard) for cluster mode.
      - Use with C(num_node_groups) and C(cluster_mode=enabled|compatible).
    type: int
  num_node_groups:
    description:
      - Number of node groups (shards) for cluster mode.
      - Use with C(replicas_per_node_group) and C(cluster_mode=enabled|compatible).
    type: int
  cluster_mode:
    description:
      - Cluster mode setting for the replication group.
      - C(disabled) for non-sharded replication group.
      - C(enabled) to create a sharded replication group.
      - C(compatible) for operations compatible with enabling cluster mode.
    type: str
    choices: [enabled, disabled, compatible]
  at_rest_encryption_enabled:
    description:
      - Enable encryption at rest.
    type: bool
    default: false
  auth_token:
    description:
      - The Redis AUTH token (for token-based auth). For Redis 6+/Valkey with RBAC, use C(user_group_ids).
    type: str
  automatic_failover:
    description:
      - Enable automatic failover (promotes a replica to primary on failure).
    type: bool
    default: false
  auto_minor_version_upgrade:
    description:
      - Enable automatic minor version upgrades during maintenance windows.
      - Note: Not all engine families support this behavior.
    type: bool
    default: false
  data_tiering_enabled:
    description:
      - Enable data tiering (where supported by the chosen node type).
    type: bool
    default: false
  global_replication_group_id:
    description:
      - Identifier of an existing Global Datastore to join.
    type: str
  ip_discovery:
    description:
      - IP address type discovery mode. Provider-specific values (e.g., C(ipv4), C(ipv6)) may apply.
    type: str
  kms_key_id:
    description:
      - KMS key ID or ARN for encryption at rest.
      - Required if C(at_rest_encryption_enabled=true) and a default key is not used.
    type: str
  network_type:
    description:
      - Network type for the replication group. Provider-specific values may apply (e.g., C(ipv4), C(ipv6), C(dual_stack)).
    type: str
  notification_topic_arn:
    description:
      - ARN of an SNS topic for notifications.
    type: str
  preferred_cache_cluster_azs:
    description:
      - Specify preferred Availability Zones for cache clusters when C(cluster_mode=disabled).
    type: list
    elements: str
    default: []
  preferred_maintenance_window:
    description:
      - Preferred maintenance window (e.g., C(sun:05:00-sun:09:00)).
    type: str
  primary_cluster_id:
    description:
      - Identifier of the primary cluster to promote as part of creating the replication group.
    type: str
  serverless_cache_snapshot_name:
    description:
      - Name of a serverless cache snapshot to restore from (when applicable).
    type: str
  snapshot_arns:
    description:
      - A list of ARNs of Redis RDB snapshots stored in S3 to restore from.
    type: list
    elements: str
  snapshot_name:
    description:
      - Name of a snapshot from which to restore.
    type: str
  snapshot_retention_limit:
    description:
      - The number of days for which ElastiCache retains automatic snapshots.
    type: int
  snapshot_window:
    description:
      - Daily time range (in UTC) when ElastiCache should create snapshots.
    type: str
  tags:
    description:
      - List of tags to assign to the replication group.
    type: list
    elements: dict
    suboptions:
      Key:
        description: Tag key.
        type: str
        required: true
      Value:
        description: Tag value.
        type: str
        required: true
  transit_encryption_mode:
    description:
      - Mode for transit encryption. Requires C(transit_encryption_enabled=true).
    type: str
    choices: [preferred, required]
  user_group_ids:
    description:
      - One or more user group IDs to associate (for Redis 6+/Valkey RBAC).
    type: list
    elements: str
  node_group_configuration:
    description:
      - Per-shard configuration when using cluster mode.
    type: list
    elements: dict
    suboptions:
      node_group_id:
        description: The ID of the node group (shard), e.g., C(0001).
        type: str
      primary_availability_zone:
        description: Preferred AZ for the primary node in this shard.
        type: str
      replica_availability_zones:
        description: List of preferred AZs for replica nodes in this shard.
        type: list
        elements: str
      replica_count:
        description: Number of replicas in this shard.
        type: int
      slots:
        description: Hash slot allocation for this shard (cluster mode).
        type: str
  log_delivery_configurations:
    description:
      - Configure delivery of engine and slow logs to CloudWatch Logs or Kinesis Firehose.
    type: list
    elements: dict
    suboptions:
      log_type:
        description: Type of log to deliver.
        type: str
        choices: [slow-log, engine-log]
      destination_type:
        description: Destination service for logs.
        type: str
        choices: [cloudwatch-logs, kinesis-firehose]
      destination_details:
        description: Destination-specific configuration details.
        type: dict
        suboptions:
          cloudwatch_logs_details:
            description: CloudWatch Logs destination details.
            type: dict
            suboptions:
              log_group:
                description: CloudWatch Logs log group name.
                type: str
          kinesis_firehose_details:
            description: Kinesis Data Firehose destination details.
            type: dict
            suboptions:
              delivery_stream:
                description: Firehose delivery stream name.
                type: str
      log_format:
        description: Log output format.
        type: str
        choices: [text, json]
      enabled:
        description: Whether this log delivery is enabled.
        type: bool
        default: true
  retain_primary_cluster:
    description:
      - When C(state=absent), whether to retain the primary cache cluster and only remove replicas.
    type: bool
  final_snapshot_identifier:
    description:
      - When C(state=absent), name of the final snapshot to create before deletion.
    type: str

  wait:
    description:
      - Wait for replication group result before returning.
    type: bool
    default: true
  hard_modify:
    description:
      - Allow destructive re-creation if required to match the requested configuration.
      - Non-destructive modifications may be applied automatically where supported.
      - Defaults to C(false).
    type: bool
extends_documentation_fragment:
  - amazon.aws.common.modules
  - amazon.aws.region.modules
  - amazon.aws.boto3
"""

RETURN = r""" # """

EXAMPLES = r"""
# Note: These examples do not set authentication details, see the AWS Guide for details.

- name: Basic example
  community.aws.elasticache_replication_group:
    name: "test-please-delete"
    description: "Basic Valkey replication group"
    state: present
    engine: valkey
    engine_version: "7.2"
    port: 6379
    node_type: cache.t3.micro
    region: "us-west-2"
    num_node_groups: 2
    cache_subnet_group: "my-subnet-group"
    security_group_ids:
      - sg-0123456789abcdef0
    tags:
      - { Key: "Name", Value: "valkey-rg-basic" }
      - { Key: "Env",  Value: "dev" }

- name: Ensure replication group is gone
  community.aws.elasticache_replication_group:
    name: "test-please-delete"
    state: absent

- name: Reboot replication group
  community.aws.elasticache_replication_group:
    name: "test-please-delete"
    state: rebooted
"""

from time import sleep

try:
    import botocore
except ImportError:
    pass  # Handled by AnsibleAWSModule

from ansible_collections.amazon.aws.plugins.module_utils.botocore import is_boto3_error_code

from ansible_collections.community.aws.plugins.module_utils.modules import AnsibleCommunityAWSModule as AnsibleAWSModule


class ElasticacheReplicationGroupManager:
    """Handles elasticache replication group creation and destruction"""

    # These statuses mean the replication group exists (it may or may not be
    # ready for modification).
    EXIST_STATUSES = ["available", "creating", "modifying", "deleting", "snapshotting", "create-failed"]
    IN_PROGRESS_STATUSES = ["creating", "modifying", "snapshotting"]
    FAILED_STATUS = "create-failed"

    def __init__(
            self,
            module,
            name,
            description,
            engine,
            engine_version,
            node_type,
            num_cache_clusters,
            port,
            cache_parameter_group,
            cache_subnet_group,
            cache_security_groups,
            security_group_ids,
            multi_az_enabled,
            transit_encryption_enabled,
            replicas_per_node_group,
            num_node_groups,
            cluster_mode,

            at_rest_encryption_enabled,
            auth_token,
            automatic_failover,
            auto_minor_version_upgrade,
            data_tiering_enabled,
            global_replication_group_id,
            ip_discovery,
            kms_key_id,
            network_type,
            notification_topic_arn,
            preferred_cache_cluster_azs,
            preferred_maintenance_window,
            primary_cluster_id,
            serverless_cache_snapshot_name,
            snapshot_arns,
            snapshot_name,
            snapshot_retention_limit,
            snapshot_window,
            tags,
            transit_encryption_mode,
            user_group_ids,

            node_group_configuration,
            log_delivery_configurations,

            retain_primary_cluster,
            final_snapshot_identifier,
            wait,
            hard_modify,
    ):
        self.module = module
        self.name = name
        self.description = description
        self.engine = engine.lower()
        self.engine_version = engine_version
        self.node_type = node_type
        self.num_cache_clusters = num_cache_clusters
        self.port = port
        self.cache_parameter_group = cache_parameter_group
        self.cache_subnet_group = cache_subnet_group
        self.cache_security_groups = cache_security_groups
        self.security_group_ids = security_group_ids
        self.automatic_failover = automatic_failover
        self.multi_az_enabled = multi_az_enabled
        self.transit_encryption_enabled = transit_encryption_enabled
        self.replicas_per_node_group = replicas_per_node_group
        self.num_node_groups = num_node_groups
        self.cluster_mode = cluster_mode

        self.at_rest_encryption_enabled = at_rest_encryption_enabled
        self.auth_token = auth_token
        self.auto_minor_version_upgrade = auto_minor_version_upgrade
        self.data_tiering_enabled = data_tiering_enabled
        self.global_replication_group_id = global_replication_group_id
        self.ip_discovery = ip_discovery
        self.kms_key_id = kms_key_id
        self.network_type = network_type
        self.notification_topic_arn = notification_topic_arn
        self.preferred_cache_cluster_azs = preferred_cache_cluster_azs
        self.preferred_maintenance_window = preferred_maintenance_window
        self.primary_cluster_id = primary_cluster_id
        self.serverless_cache_snapshot_name = serverless_cache_snapshot_name
        self.snapshot_arns = snapshot_arns
        self.snapshot_name = snapshot_name
        self.snapshot_retention_limit = snapshot_retention_limit
        self.snapshot_window = snapshot_window
        self.tags = tags
        self.transit_encryption_mode = transit_encryption_mode
        self.user_group_ids = user_group_ids

        self.node_group_configuration = node_group_configuration
        self.log_delivery_configurations = log_delivery_configurations

        self.retain_primary_cluster = retain_primary_cluster
        self.final_snapshot_identifier = final_snapshot_identifier

        self.wait = wait
        self.hard_modify = hard_modify

        self.changed = False
        self.data = None
        self.status = "gone"
        self.conn = self._get_elasticache_connection()
        self._refresh_data()

    def ensure_present(self):
        """Ensure replication group exists or create it if not"""
        if self.exists():
            self.sync()
        else:
            self.create()

    def ensure_absent(self):
        """Ensure replication group is gone or delete it if not"""
        self.delete()

    def ensure_rebooted(self):
        """Replication group reboot is not supported by this module"""
        self.module.fail_json(msg="state 'rebooted' is not supported when replication_group is true")

    def exists(self):
        """Check if replication group exists"""
        return self.status in self.EXIST_STATUSES

    def create(self):
        """Create an ElastiCache replication group"""
        if self.status == "available":
            return
        if self.status in self.IN_PROGRESS_STATUSES:
            if self.wait:
                self._wait_for_status("available")
            return
        if self.status == self.FAILED_STATUS:
            self.module.fail_json(
                msg=f"'{self.name}' is in {self.status} status. Cannot create. Delete and recreate the replication group."
            )
        if self.status == "deleting":
            if self.wait:
                self._wait_for_status("gone")
            else:
                self.module.fail_json(msg=f"'{self.name}' is currently deleting. Cannot create.")

        kwargs = dict(
            ReplicationGroupId=self.name,
            ReplicationGroupDescription=self.description,
            CacheNodeType=self.node_type,
            Engine=self.engine,
        )
        if self.engine_version:
            kwargs["EngineVersion"] = self.engine_version
        if self.num_cache_clusters is not None:
            kwargs["NumCacheClusters"] = self.num_cache_clusters
        if self.port is not None:
            kwargs["Port"] = self.port
        if self.cache_parameter_group:
            kwargs["CacheParameterGroupName"] = self.cache_parameter_group
        if self.cache_subnet_group:
            kwargs["CacheSubnetGroupName"] = self.cache_subnet_group
        if self.cache_security_groups:
            kwargs["CacheSecurityGroupNames"] = self.cache_security_groups
        if self.security_group_ids:
            kwargs["SecurityGroupIds"] = self.security_group_ids
        if self.automatic_failover is not None:
            kwargs["AutomaticFailoverEnabled"] = self.automatic_failover
        if self.multi_az_enabled is not None:
            kwargs["MultiAZEnabled"] = self.multi_az_enabled
        if self.transit_encryption_enabled is not None:
            kwargs["TransitEncryptionEnabled"] = self.transit_encryption_enabled
        if self.replicas_per_node_group is not None:
            kwargs["ReplicasPerNodeGroup"] = self.replicas_per_node_group
        if self.num_node_groups is not None:
            kwargs["NumNodeGroups"] = self.num_node_groups
        if self.cluster_mode is not None:
            kwargs["ClusterMode"] = self.cluster_mode

        if self.at_rest_encryption_enabled is not None:
            kwargs["AtRestEncryptionEnabled"] = self.at_rest_encryption_enabled
        if self.auth_token is not None:
            kwargs["AuthToken"] = self.auth_token
        if self.data_tiering_enabled is not None:
            kwargs["DataTieringEnabled"] = self.data_tiering_enabled
        if self.global_replication_group_id is not None:
            kwargs["GlobalReplicationGroupId"] = self.global_replication_group_id
        if self.ip_discovery is not None:
            kwargs["IpDiscovery"] = self.ip_discovery
        if self.kms_key_id is not None:
            kwargs["KmsKeyId"] = self.kms_key_id
        if self.network_type is not None:
            kwargs["NetworkType"] = self.network_type
        if self.notification_topic_arn is not None:
            kwargs["NotificationTopicArn"] = self.notification_topic_arn
        if self.preferred_cache_cluster_azs is not None:
            kwargs["PreferredCacheClusterAZs"] = self.preferred_cache_cluster_azs
        if self.preferred_maintenance_window is not None:
            kwargs["PreferredMaintenanceWindow"] = self.preferred_maintenance_window
        if self.primary_cluster_id is not None:
            kwargs["PrimaryClusterId"] = self.primary_cluster_id
        if self.serverless_cache_snapshot_name is not None:
            kwargs["ServerlessCacheSnapshotName"] = self.serverless_cache_snapshot_name
        if self.snapshot_arns is not None:
            kwargs["SnapshotArns"] = self.snapshot_arns
        if self.snapshot_name is not None:
            kwargs["SnapshotName"] = self.snapshot_name
        if self.snapshot_retention_limit is not None:
            kwargs["SnapshotRetentionLimit"] = self.snapshot_retention_limit
        if self.snapshot_window is not None:
            kwargs["SnapshotWindow"] = self.snapshot_window
        if self.tags is not None:
            kwargs["Tags"] = self.tags
        if self.transit_encryption_enabled is not None:
            kwargs["TransitEncryptionEnabled"] = self.transit_encryption_enabled
        if self.user_group_ids is not None:
            kwargs["UserGroupIds"] = self.user_group_ids

        if self.node_group_configuration is not None:
            kwargs["NodeGroupConfiguration"] = self._build_node_group_configuration(self.node_group_configuration)
        if self.log_delivery_configurations is not None:
            kwargs["LogDeliveryConfigurations"] = self._build_log_delivery_configurations(
                self.log_delivery_configurations)

        try:
            self.conn.create_replication_group(**kwargs)
        except (botocore.exceptions.ClientError, botocore.exceptions.BotoCoreError) as e:
            self.module.fail_json_aws(e, msg="Failed to create replication group")

        self._refresh_data()
        self.changed = True
        if self.wait:
            self._wait_for_status("available")
        return True

    def delete(self):
        """Destroy an ElastiCache replication group"""
        if self.status == "gone":
            return
        if self.status == "deleting":
            if self.wait:
                self._wait_for_status("gone")
            return
        if self.status in self.IN_PROGRESS_STATUSES:
            if self.wait:
                self._wait_for_status("available")
            else:
                self.module.fail_json(msg=f"'{self.name}' is currently {self.status}. Cannot delete.")

        kwargs = dict(ReplicationGroupId=self.name)
        if self.retain_primary_cluster is not None:
            kwargs["RetainPrimaryCluster"] = self.retain_primary_cluster

        if self.final_snapshot_identifier is not None:
            kwargs["FinalSnapshotIdentifier"] = self.final_snapshot_identifier

        try:
            response = self.conn.delete_replication_group(**kwargs)
        except (botocore.exceptions.ClientError, botocore.exceptions.BotoCoreError) as e:
            self.module.fail_json_aws(e, msg="Failed to delete replication group")

        replication_group_data = response.get("ReplicationGroup", None)
        self._refresh_data(replication_group_data)

        self.changed = True
        if self.wait:
            self._wait_for_status("gone")

    def sync(self):
        """Sync settings to replication group if required"""
        if not self.exists():
            self.module.fail_json(msg=f"'{self.name}' is {self.status}. Cannot sync.")

        if self.status == self.FAILED_STATUS:
            self.module.fail_json(
                msg=f"'{self.name}' is in {self.status} status. Cannot sync. Delete and recreate the replication group."
            )

        if self.status in self.IN_PROGRESS_STATUSES:
            if self.wait:
                self._wait_for_status("available")
            else:
                return

        if self._requires_modification():
            self.modify()

    def modify(self):
        """Modify the replication group."""
        pass #todo: add modification code

    def get_info(self):
        """Return basic info about the replication group"""
        info = {"name": self.name, "status": self.status}
        if self.data:
            info["data"] = self.data
        return info

    def _wait_for_status(self, awaited_status):
        """Wait for status to change from present status to awaited_status"""
        status_map = {"creating": "available", "modifying": "available", "snapshotting": "available",
                      "deleting": "gone"}
        if self.status == awaited_status:
            return
        if status_map[self.status] != awaited_status:
            self.module.fail_json(
                msg=f"Invalid awaited status. '{self.status}' cannot transition to '{awaited_status}'"
            )

        if awaited_status not in set(status_map.values()):
            self.module.fail_json(msg=f"'{awaited_status}' is not a valid awaited status.")

        while True:
            sleep(1)
            self._refresh_data()
            if self.status == awaited_status:
                break

    def _requires_modification(self):
        """Check if replication group requires (nondestructive) modification"""
        if self.engine_version and self.data.get("EngineVersion") != self.engine_version:
            return True

        cache_security_groups = [sg["CacheSecurityGroupName"] for sg in self.data.get("CacheSecurityGroups", [])]
        if self.cache_security_groups and set(cache_security_groups) != set(self.cache_security_groups):
            return True

        if self.security_group_ids:
            vpc_security_groups = [sg["SecurityGroupId"] for sg in self.data.get("SecurityGroups", [])]
            if set(vpc_security_groups) != set(self.security_group_ids):
                return True

        if self.automatic_failover is not None and self.data.get("AutomaticFailover") != self.automatic_failover:
            return True

        if self.multi_az_enabled is not None and self.data.get("MultiAZ") != self.multi_az_enabled:
            return True

        if (
                self.transit_encryption_enabled is not None
                and self.data.get("TransitEncryptionEnabled") != self.transit_encryption_enabled
        ):
            return True

        if self.cache_parameter_group:
            current_group = self.data.get("CacheParameterGroup", {}).get("CacheParameterGroupName")
            if current_group and current_group != self.cache_parameter_group:
                return True

        return False

    def _get_elasticache_connection(self):
        """Get an elasticache connection"""
        try:
            return self.module.client("elasticache")
        except (botocore.exceptions.ClientError, botocore.exceptions.BotoCoreError) as e:
            self.module.fail_json_aws(e, msg="Failed to connect to AWS")

    def _refresh_data(self, replication_group_data=None):
        """Refresh data about this replication group"""
        if replication_group_data is None:
            try:
                response = self.conn.describe_replication_groups(ReplicationGroupId=self.name)
            except is_boto3_error_code("ReplicationGroupNotFoundFault"):
                self.data = None
                self.status = "gone"
                return
            except botocore.exceptions.ClientError as e:  # pylint: disable=duplicate-except
                self.module.fail_json_aws(e, msg="Failed to describe replication groups")
            replication_group_data = response["ReplicationGroups"][0]
        self.data = replication_group_data
        self.status = self.data["Status"]

    def _build_node_group_configuration(self, param_list):
        if not param_list:
            return None
        out = []
        for ng in param_list:
            item = {}
            if ng.get("node_group_id") is not None:
                item["NodeGroupId"] = ng["node_group_id"]
            if ng.get("primary_availability_zone") is not None:
                item["PrimaryAvailabilityZone"] = ng["primary_availability_zone"]
            if ng.get("replica_availability_zones") is not None:
                item["ReplicaAvailabilityZones"] = ng["replica_availability_zones"]
            if ng.get("replica_count") is not None:
                item["ReplicaCount"] = ng["replica_count"]
            if ng.get("slots") is not None:
                item["Slots"] = ng["slots"]
            out.append(item)
        return out

    def _build_log_delivery_configurations(self, items):
        if not items:
            return None

        out = []
        for cfg in items:
            entry = {}

            lt = cfg.get("log_type")
            if lt is not None:
                entry[
                    "LogType"] = lt

            dt = cfg.get("destination_type")
            if dt is not None:
                entry[
                    "DestinationType"] = dt

            lf = cfg.get("log_format")
            if lf is not None:
                entry[
                    "LogFormat"] = lf

            if cfg.get("enabled") is not None:
                entry["Enabled"] = bool(cfg[
                                            "enabled"])

            dd = cfg.get("destination_details") or {}
            cw = dd.get("cloudwatch_logs_details") or {}
            fh = dd.get("kinesis_firehose_details") or {}

            dest_details = {}
            if cw.get("log_group"):
                dest_details["CloudWatchLogsDetails"] = {"LogGroup": cw[
                    "log_group"]}
            if fh.get("delivery_stream"):
                dest_details["KinesisFirehoseDetails"] = {"DeliveryStream": fh[
                    "delivery_stream"]}

            if dest_details:
                entry[
                    "DestinationDetails"] = dest_details

            out.append(entry)

        return out


def main():
    """elasticache ansible module"""
    argument_spec = dict(
        state=dict(required=True, choices=["present", "absent", "rebooted"]),
        name=dict(required=True, type="str"),
        description=dict(required=True, type="str"),
        engine=dict(default="valkey", choices=["valkey", "redis"]),
        engine_version=dict(default=""),
        node_type=dict(default="cache.t2.small"),
        num_cache_clusters=dict(type="int"),
        port=dict(default=6379, type="int"),
        cache_parameter_group=dict(default="", aliases=["parameter_group"]),
        cache_subnet_group=dict(default=""),
        cache_security_groups=dict(default=[], type="list", elements="str"),
        security_group_ids=dict(default=[], type="list", elements="str"),
        multi_az_enabled=dict(default=False, type="bool"),
        transit_encryption_enabled=dict(default=False, type="bool"),
        replicas_per_node_group=dict(default=None, type="int"),
        num_node_groups=dict(default=None, type="int"),
        cluster_mode=dict(type="str", choices=["enabled", "disabled", "compatible"]),

        at_rest_encryption_enabled=dict(default=False, type="bool"),
        auth_token=dict(default=None, type="str"),
        automatic_failover=dict(default=False, type="bool"),
        auto_minor_version_upgrade=dict(default=False, type="bool"),
        data_tiering_enabled=dict(default=False, type="bool"),
        global_replication_group_id=dict(default=None, type="str"),
        ip_discovery=dict(default=None, type="str"),
        kms_key_id=dict(default=None, type="str"),
        network_type=dict(default=None, type="str"),
        notification_topic_arn=dict(default=None, type="str"),
        preferred_cache_cluster_azs=dict(default=[], type="list", elements="str"),
        preferred_maintenance_window=dict(default=None, type="str"),
        primary_cluster_id=dict(default=None, type="str"),
        serverless_cache_snapshot_name=dict(default=None, type="str"),
        snapshot_arns=dict(default=None, type="list", elements="str"),
        snapshot_name=dict(default=None, type="str"),
        snapshot_retention_limit=dict(default=None, type="int"),
        snapshot_window=dict(default=None, type="str"),
        tags=dict(
            default=None,
            type="list",
            elements="dict",
            options=dict(
                Key=dict(type="str", required=True),
                Value=dict(type="str", required=True),
            ),
        ),
        transit_encryption_mode=dict(type="str", choices=["preferred", "required"]),
        user_group_ids=dict(default=None, type="list", elements="str"),

        node_group_configuration=dict(
            type='list',
            elements='dict',
            options=dict(
                node_group_id=dict(type='str'),
                primary_availability_zone=dict(type='str'),
                replica_availability_zones=dict(type='list', elements='str'),
                replica_count=dict(type='int'),
                slots=dict(type='str'),
            )
        ),
        log_delivery_configurations=dict(
            type='list',
            elements='dict',
            options=dict(
                log_type=dict(type='str', choices=['slow-log', 'engine-log']),
                destination_type=dict(type='str', choices=['cloudwatch-logs', 'kinesis-firehose']),
                destination_details=dict(
                    type='dict',
                    options=dict(
                        cloudwatch_logs_details=dict(
                            type='dict',
                            options=dict(
                                log_group=dict(type='str')
                            )
                        ),
                        kinesis_firehose_details=dict(
                            type='dict',
                            options=dict(
                                delivery_stream=dict(type='str')
                            )
                        ),
                    ),
                ),
                log_format=dict(type='str', choices=['text', 'json']),
                enabled=dict(type='bool', default=True),
            ),
        ),

        retain_primary_cluster=dict(default=None, type='bool'),
        final_snapshot_identifier=dict(default=None, type='str'),
        wait=dict(default=True, type="bool"),
        hard_modify=dict(type="bool"),

    )

    module = AnsibleAWSModule(
        argument_spec=argument_spec,
    )

    name = module.params["name"]
    state = module.params["state"]
    engine = module.params["engine"]
    description = module.params["description"]
    engine_version = module.params["engine_version"]
    node_type = module.params["node_type"]
    num_cache_clusters = module.params["num_cache_clusters"]
    port = module.params["port"]
    cache_parameter_group = module.params["cache_parameter_group"]
    cache_subnet_group = module.params["cache_subnet_group"]
    cache_security_groups = module.params["cache_security_groups"]
    security_group_ids = module.params["security_group_ids"]
    multi_az_enabled = module.params["multi_az_enabled"]
    transit_encryption_enabled = module.params["transit_encryption_enabled"]
    replicas_per_node_group = module.params["replicas_per_node_group"]
    num_node_groups = module.params["num_node_groups"]
    cluster_mode = module.params["cluster_mode"]

    at_rest_encryption_enabled = module.params["at_rest_encryption_enabled"]
    auth_token = module.params["auth_token"]
    automatic_failover = module.params["automatic_failover"]
    auto_minor_version_upgrade = module.params["auto_minor_version_upgrade"]
    data_tiering_enabled = module.params["data_tiering_enabled"]
    global_replication_group_id = module.params["global_replication_group_id"]
    ip_discovery = module.params["ip_discovery"]
    kms_key_id = module.params["kms_key_id"]
    network_type = module.params["network_type"]
    notification_topic_arn = module.params["notification_topic_arn"]
    preferred_cache_cluster_azs = module.params["preferred_cache_cluster_azs"]
    preferred_maintenance_window = module.params["preferred_maintenance_window"]
    primary_cluster_id = module.params["primary_cluster_id"]
    serverless_cache_snapshot_name = module.params["serverless_cache_snapshot_name"]
    snapshot_arns = module.params["snapshot_arns"]
    snapshot_name = module.params["snapshot_name"]
    snapshot_retention_limit = module.params["snapshot_retention_limit"]
    snapshot_window = module.params["snapshot_window"]
    tags = module.params["tags"]
    transit_encryption_mode = module.params["transit_encryption_mode"]
    user_group_ids = module.params["user_group_ids"]

    node_group_configuration = module.params["node_group_configuration"]
    log_delivery_configurations = module.params["log_delivery_configurations"]

    retain_primary_cluster = module.params["retain_primary_cluster"]
    final_snapshot_identifier = module.params["final_snapshot_identifier"]

    wait = module.params["wait"]
    hard_modify = module.params["hard_modify"]

    if cache_subnet_group and cache_security_groups:
        module.fail_json(msg="Can't specify both cache_subnet_group and cache_security_groups")

    elasticache_replication_group_manager = ElasticacheReplicationGroupManager(
        module=module,
        name=name,
        description=description,
        engine=engine,
        engine_version=engine_version,
        node_type=node_type,
        num_cache_clusters=num_cache_clusters,
        port=port,
        cache_parameter_group=cache_parameter_group,
        cache_subnet_group=cache_subnet_group,
        cache_security_groups=cache_security_groups,
        security_group_ids=security_group_ids,
        multi_az_enabled=multi_az_enabled,
        transit_encryption_enabled=transit_encryption_enabled,
        replicas_per_node_group=replicas_per_node_group,
        num_node_groups=num_node_groups,
        cluster_mode=cluster_mode,

        at_rest_encryption_enabled=at_rest_encryption_enabled,
        auth_token=auth_token,
        automatic_failover=automatic_failover,
        auto_minor_version_upgrade=auto_minor_version_upgrade,
        data_tiering_enabled=data_tiering_enabled,
        global_replication_group_id=global_replication_group_id,
        ip_discovery=ip_discovery,
        kms_key_id=kms_key_id,
        network_type=network_type,
        notification_topic_arn=notification_topic_arn,
        preferred_cache_cluster_azs=preferred_cache_cluster_azs,
        preferred_maintenance_window=preferred_maintenance_window,
        primary_cluster_id=primary_cluster_id,
        serverless_cache_snapshot_name=serverless_cache_snapshot_name,
        snapshot_arns=snapshot_arns,
        snapshot_name=snapshot_name,
        snapshot_retention_limit=snapshot_retention_limit,
        snapshot_window=snapshot_window,
        tags=tags,
        transit_encryption_mode=transit_encryption_mode,
        user_group_ids=user_group_ids,

        node_group_configuration=node_group_configuration,
        log_delivery_configurations=log_delivery_configurations,

        retain_primary_cluster=retain_primary_cluster,
        final_snapshot_identifier=final_snapshot_identifier,

        wait=wait,
        hard_modify=hard_modify,
    )

    if state == "present":
        elasticache_replication_group_manager.ensure_present()
    elif state == "absent":
        elasticache_replication_group_manager.ensure_absent()
    elif state == "rebooted":
        elasticache_replication_group_manager.ensure_rebooted()

    facts_result = dict(changed=elasticache_replication_group_manager.changed,
                        elasticache=elasticache_replication_group_manager.get_info())

    module.exit_json(**facts_result)


if __name__ == "__main__":
    main()
