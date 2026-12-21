# test_catalog.py
#
# This file is part of vfiasco.
#
# Copyright (c) 2026 Red Hat, Inc.
#
# SPDX-License-Identifier: GPL-2.0-only

TEST_LIST = [
    (
        "all_test",
        "run all tests in sequence (depends on HW, can take half a day to complete)",
    ),
    ("vm_install_test", "run the test about intsalling a vm on virtio block disk"),
    ("import_a_vm_test", "run the test about importing a vm"),
    (
        "import_vm_pxe_installation_xml",
        "run the test about import a pxe vm installation xml",
    ),
    ("boot_test", "run the test about boot a vm with a pf/vf"),
    (
        "ats_property_test",
        "boot a domain with a device 3 times to validate ATS property",
    ),
    ("bar_alignment_test", "boot a domain with a device and check BAR alignment"),
    ("boot_multi_nic_test", "run the test about boot a vm with multi pfs/vfs"),
    (
        "boot_with_max_vfs_test",
        'only for feature "vf"; run the test about boot a vm with max vfs',
    ),
    ("reboot_test", "run the test about reboot a vm with a pf/vf"),
    ("shutdown_test", "run the test about shutdown a vm with a pf/vf"),
    ("hotplug_test", "run the test about hot plug a pf/vf"),
    ("hotplug_multi_vfs_test", "run the test about hot plug multi pfs/vfs"),
    ("hotplug_multi_nic_test", "hot-plug multiple NIC devices (PFs/VFs) into a domain"),
    ("hotunplug_test", "run the test about hot unplug a pf/vf"),
    ("hotunplug_multi_nic_test", "run the test about hot unplug multi pfs/vfs"),
    (
        "pf_vfs_test",
        'only for feature "vf"; run the test about assign 1 PF and 2 VFs to a domain',
    ),
    (
        "boot_multidomain_test",
        "run the test about assign multiple PFs or VFs to multiple guests",
    ),
    ("hotplug_max_vfs_test", "run the test about hotplug max vfs to a running domain"),
    (
        "hotunplug_max_vfs_test",
        "run the test about hotunplug max vfs from a running domain",
    ),
    ("hugepage_2M_test", "run the basic test about 2M hugepage"),
    ("hugepage_2M_boot_test", "boot a domain with 2M hugepage support"),
    ("hugepage_2M_reboot_test", "reboot a domain with 2M hugepage support"),
    ("hugepage_2M_shutdown_test", "shutdown a domain with 2M hugepage support"),
    (
        "hugepage_2M_hotplug_test",
        "hot-plug devices on a domain with 2M hugepage support",
    ),
    (
        "hugepage_2M_hotunplug_test",
        "hot-unplug devices from a domain with 2M hugepage support",
    ),
    ("hugepage_1G_test", "run the basic test about 1G hugepage"),
    ("hugepage_1G_boot_test", "boot a domain with 1G hugepage support"),
    ("hugepage_1G_reboot_test", "reboot a domain with 1G hugepage support"),
    ("hugepage_1G_shutdown_test", "shutdown a domain with 1G hugepage support"),
    (
        "hugepage_1G_hotplug_test",
        "hot-plug devices on a domain with 1G hugepage support",
    ),
    (
        "hugepage_1G_hotunplug_test",
        "hot-unplug devices from a domain with 1G hugepage support",
    ),
    (
        "create_max_vfs_test",
        "run the test about create the max vfs which the NIC support",
    ),
    (
        "boot_with_specified_addr_device",
        "run the test about boot a vm with a VF/PF which has specified PCI address",
    ),
    (
        "boot_with_multifunction_device_test",
        "run the test about boot a vm with VFs/PFs whicn multifunction=on",
    ),
    (
        "balloon_compatible_test",
        "run the test about boot a vm with a VF/PF and a balloon device",
    ),
    (
        "change_mac_address_test",
        "run the test about change the mac address of pfs/vfs in vm",
    ),
    (
        "change_mac_address_without_trust_test",
        "change VF MAC address in domain without trust mode",
    ),
    (
        "hotunplug_multifunc_device_test",
        "run the test about hot-unplug the multifunction=on pfs/vfs",
    ),
    (
        "check_vfio_pci_properties",
        "run the test about check qemu-kvm -device vfio-pci,? properties",
    ),
    (
        "hotplug_and_hotunplug_100_times_test",
        "hot-plug and hot-unplug device 100 times",
    ),
    (
        "hotplug_and_hotunplug_500_times_test",
        "run the test about 500 times Hotplug/Hotunplug",
    ),
    (
        "nodedev_detach_and_attach_device_test",
        "detach nodedev and immediately attach to domain",
    ),
    (
        "generate_invalid_num_vf_test",
        "run the test about generate more than max VFs or -1 VF from one PF",
    ),
    (
        "start_shutdown_with_device_100_times_test",
        "run the test about Start/shutdown guest with VF for 100 times",
    ),
    (
        "create_destroy_guest_with_device_100_times_test",
        "run the test about Create then destroy the vm which has a PF/VF for 100 times",
    ),
    (
        "repeatedly_create_and_disable_vf_test",
        "run the test about repeatedly enable and disable VF",
    ),
    (
        "check_memory_leaks_test",
        "check for memory leaks after hotplug and hotunplug operations",
    ),
    ("io_test", "run dd direct I/O read test on a passthrough block device (NVMe)"),
    (
        "fio_test",
        "run fio random read test on a passthrough block device (NVMe, requires fio)",
    ),
    ("check_network_status", "run the test about check the vm network status"),
    (
        "remove_pf_driver_while_vf_is_used",
        "run the test about remove the pf driver on host while its vf is used in guest",
    ),
    (
        "unbind_pf_driver_while_vf_is_used",
        "run the test about unbind the pf driver on host while its vf is used in guest",
    ),
    (
        "change_vf_number_while_vf_is_used",
        "run the test about set the vf number to 0 on host while its vf is used in guest",
    ),
    (
        "two_domains_large_memory_test",
        "run the test about booting two guests each with large memory and a VF/PF, then do domain shutdown/restart repeatedly",
    ),
    (
        "change_vf_number_while_another_pf_is_unbound",
        "run the test about change the vf number of one pf while another pf is unbound",
    ),
    (
        "change_vf_number_while_another_vf_is_unbound",
        "run the test about change the vf number of one pf while the vf of another pf is unbound",
    ),
    (
        "change_vf_number_while_another_vf_is_used",
        "run the test about change the vf number of one pf while the vf of another pf is used",
    ),
    (
        "one_domain_large_memory_test",
        "run the test about booting one guest with large memory and a VF/PF, then do system reboot/system_reset repeatedly",
    ),
    (
        "vfio_inclusive_group_and_intel_iommu_test",
        "test multiple PFs in same IOMMU group with Intel IOMMU",
    ),
    (
        "vfio_inclusive_group_and_virtio_iommu_test",
        "test multiple PFs in same IOMMU group with virtio IOMMU",
    ),
    ("intel_iommu_test", "test VFIO devices with Intel IOMMU"),
    ("virtio_iommu_test", "test VFIO devices with virtio IOMMU"),
    (
        "boot_with_failover_vf_test",
        "start a domain with failover VF and failover virtio device",
    ),
    ("hotplug_failover_vf_test", "hot-plug a failover VF into a domain"),
    ("hotunplug_failover_vf_test", "hot-unplug a failover VF from a domain"),
    (
        "hotunplug_failover_vf_and_virtio_device_test",
        "run the test about hotunplug the vf after hotunplug the failover virtio device",
    ),
    (
        "load_and_unload_device_driver_test",
        "run the test about load and unload vf driver repeatedly",
    ),
    (
        "hotunplug_and_hotplug_vfio_device_after_hotunplug_virtio_device",
        "run the test about hotunplug and hotplug the vfio device after hotunplug virtio device",
    ),
    (
        "boot_with_vhost_macvtap_test",
        "run the test about boot a vm with vhost=on macvtap(source device:vf/pf)",
    ),
    (
        "boot_with_qemu_macvtap_test",
        "run the test about boot a vm with vhost=off macvtap(source device:vf/pf)",
    ),
    (
        "hotplug_and_hotunplug_test",
        "run the test about hot plugging and unplugging 2 pf or vf devices for only once",
    ),
    ("disable_rombar_test", "run the test about disable the vf/pf rombar option"),
    (
        "eeh_boot_test",
        "EEH boot test (PowerPC). Attach at end of test loop — PCI card lost after test, reboot host to recover.",
    ),
    (
        "eeh_hotplug_test",
        "EEH hotplug test (PowerPC). Attach at end of test loop — PCI card lost after test, reboot host to recover.",
    ),
    (
        "eeh_negative_test",
        "EEH negative test (PowerPC). Attach at end of test loop — PCI card lost after test, reboot host to recover.",
    ),
    (
        "hotplug_and_hotunplug_reduce_lock_test",
        "reduce the size that the vm process can be locked into memory, then run hotplug and unplug test 80 times",
    ),
    (
        "live_migrate_no_device",
        "live migrate a vm with only virtio NIC (no VFIO device attached)",
    ),
    (
        "live_migrate_with_device",
        "live migrate a vm with a VFIO device attached (adaptive maxdowntime)",
    ),
    (
        "live_migrate_ping_pong_with_device",
        "live migrate a vm with a VFIO device to destination and back to source",
    ),
    (
        "live_migrate_with_device_iperf",
        "live migrate a vm with a VFIO device under iperf3 workload (dirty page stress)",
    ),
    (
        "cancel_live_migrate_with_device",
        "start migration of a vm with vf/pf, cancel with domjobabort when active, verify vm still works on source",
    ),
    (
        "cancel_and_live_migrate_with_device",
        "cancel migration of a vm with vf/pf when active, verify on source, then retry and complete migration",
    ),
    (
        "live_migrate_after_hotplug_hotunplug_device",
        "boot vm without device, hotplug then hotunplug a vf/pf, then migrate the bare vm",
    ),
    (
        "boot_with_vhost_macvtap_vlan_test",
        "run the test about boot a vm with vhost=on macvtap(source device:vf/pf) + vlan",
    ),
    ("boot_with_vlan_device_test", "run the test about boot a vm with a vf + vlan"),
    (
        "check_active_irqbalance_status_test",
        "run the test about check the irq distribution info when irqbalance service is active",
    ),
    (
        "check_inactive_irqbalance_status_test",
        "run the test about check the irq distribution info when irqbalance service is inactive",
    ),
    (
        "numa_test",
        "run the test with 4 numa nodes and all 4 numa policies in a vm, check numa nodes inside the guest",
    ),
    ("vm_install_scsi_disk_test", "run the test to install a vm on virtio scsi disk"),
    ("vf_token_test", "run the test about testing the token between vf and pf"),
    (
        "check_pci_aer_error_test",
        "run the test about injecting the aer error into the vm with a vf",
    ),
    (
        "boot_with_other_pfs_in_iommu_not_unbound",
        "run the test to boot a vm with a pf device, but keep other pf devices in the same iommu group not unbound",
    ),
    (
        "boot_second_domain_with_pf_in_same_iommu",
        "run the test to boot two vms, but assign pfs in the same iommu group to them",
    ),
    (
        "boot_second_domain_with_same_pf",
        "run the test to boot two vms, but assign the same pf device to both vms",
    ),
    ("import_sev_vm_test", "run the test to import a AMD + SEV vm"),
    ("hugepage_16M_test", "run the basic test about 16M hugepage on power8 host"),
    (
        "live_migrate_with_failover_vf",
        "run the test about migrating the vm with a failover vf",
    ),
    (
        "live_migrate_after_hotunplug_failover_vf",
        "run the test about migrating the vm after hot-unplugging all failover devices",
    ),
    (
        "cancel_live_migrate_with_failover_vf",
        "cancel the failover vf migration when migration status is active",
    ),
    (
        "cancel_and_live_migrate_with_failover_vf",
        "after cancelling failover vf migration, migrate the vm again",
    ),
    (
        "live_migrate_with_two_failover_vfs_one_pf",
        "live migrate vf with two failover vfs based on one pf",
    ),
    (
        "live_migrate_with_two_failover_vfs_two_pfs",
        "live migrate a domain with two failover VFs based on two PFs",
    ),
    ("binding_test", "test network device binding in domain"),
    (
        "vfio_repeated_device_use_test",
        "test repeated use of VFIO devices in multiple domains",
    ),
    (
        "hot_unplug_all_vfs_with_mac_address",
        "hot-unplug all max VFs/PFs with MAC address assignment",
    ),
    (
        "boot_with_hostdev_and_virtual_nic_test",
        "boot domain with VFIO device and virtual NIC",
    ),
    (
        "vfio_zero_page_mapping_after_2M_instances",
        "verify VFIO zero page mapping after 2M guest instances",
    ),
    ("INTx_test", "test INTx interrupt mode with PF devices"),
    ("INTx_boot_test", "boot a domain with INTx PF devices"),
    ("INTx_reboot_test", "reboot a domain with INTx PF devices"),
    ("INTx_shutdown_test", "shutdown a domain with INTx PF devices"),
    ("INTx_hotplug_test", "hot-plug INTx PF devices into a domain"),
    ("INTx_hotunplug_test", "hot-unplug INTx PF devices from a domain"),
    ("suspend_resume_test", "suspend and resume a domain with VFIO devices"),
    (
        "hotplug_hotunplug_suspend_resume_test",
        "hot-plug, hot-unplug, and suspend/resume a domain",
    ),
    (
        "virtiomem_compatible_test",
        "run the test to check if the pf/vfs work well with the virtio-mem device",
    ),
    (
        "virtiomem_viommu_compatible_test",
        "run the test to check if the pf/vfs work well with the virtio-mem device and intel iommu device",
    ),
]

# A loop is (label, [items]). An item is a test name or another loop name.
LOOPS = {
    # Reusable fragments - building blocks, not offered as --test_loop
    "pci-lifecycle": ("PCI lifecycle", ["boot_test", "reboot_test", "shutdown_test"]),
    "pci-hotplug": ("PCI hotplug", ["hotplug_test", "hotunplug_test"]),
    "pci-validation": (
        "VFIO validation",
        ["vfio_repeated_device_use_test", "bar_alignment_test"],
    ),
    "pci-configuration": (
        "PCI configuration",
        ["boot_with_specified_addr_device", "balloon_compatible_test"],
    ),
    "pci-multifunction": (
        "Multifunction passthrough",
        ["boot_with_multifunction_device_test", "hotunplug_multifunc_device_test"],
    ),
    "pci-stress": (
        "PCI hotplug / boot-shutdown / create-destroy stress",
        [
            "hotplug_and_hotunplug_500_times_test",
            "start_shutdown_with_device_100_times_test",
            "create_destroy_guest_with_device_100_times_test",
        ],
    ),
    "hotplug-repeat": (
        "Repeated hotplug (3x, 100x)",
        ["hotplug_and_hotunplug_test", "hotplug_and_hotunplug_100_times_test"],
    ),
    "network-smoke": ("Network smoke", ["check_network_status"]),
    "network-configuration": (
        "Network configuration",
        [
            "change_mac_address_test",
            "boot_with_vhost_macvtap_test",
            "boot_with_qemu_macvtap_test",
        ],
    ),
    "multi-device": (
        "Multiple PF/VF devices",
        [
            "pf_vfs_test",
            "boot_multidomain_test",
            "boot_multi_nic_test",
            "hotplug_multi_nic_test",
            "hotunplug_multi_nic_test",
        ],
    ),
    "sriov-basic": ("Basic SR-IOV", ["create_max_vfs_test"]),
    "sriov-max-vfs": ("Max VFs", ["boot_with_max_vfs_test"]),
    "sriov-stress": (
        "SR-IOV stress",
        [
            "repeatedly_create_and_disable_vf_test",
            "check_memory_leaks_test",
            "remove_pf_driver_while_vf_is_used",
            "unbind_pf_driver_while_vf_is_used",
            "change_vf_number_while_vf_is_used",
            "change_vf_number_while_another_pf_is_unbound",
            "change_vf_number_while_another_vf_is_unbound",
            "change_vf_number_while_another_vf_is_used",
            "load_and_unload_device_driver_test",
        ],
    ),
    # Tiers
    "tier1": (
        "Tier 1 (smoke)",
        [
            "network-smoke",
            "pci-lifecycle",
            "pci-hotplug",
            "multi-device",
            "pci-validation",
        ],
    ),
    "tier2": (
        "Tier 2 (functional)",
        [
            "sriov-basic",
            "boot_with_specified_addr_device",
            "pci-multifunction",
            "balloon_compatible_test",
            "network-configuration",
        ],
    ),
    "tier3": (
        "Tier 3 (stress / destructive)",
        [
            "pci-stress",
            "sriov-stress",
            "hotunplug_and_hotplug_vfio_device_after_hotunplug_virtio_device",
        ],
    ),
    # GPU
    "gpu-core": (
        "GPU core lifecycle (any GPU mode)",
        [
            "boot_test",
            "reboot_test",
            "shutdown_test",
            "vfio_repeated_device_use_test",
        ],
    ),
    "gpu-hotplug": (
        "GPU hotplug (mdev cannot hotplug)",
        ["hotplug_test", "hotunplug_test"],
    ),
    "gpu-platform": (
        "GPU platform checks - Grace ATS, large BAR (opt-in)",
        ["ats_property_test", "bar_alignment_test"],
    ),
    "gpu-pf": (
        "GPU PF passthrough",
        [
            "gpu-core",
            "gpu-hotplug",
            "pci-configuration",
            "disable_rombar_test",
        ],
    ),
    "vgpu": ("SR-IOV vGPU", ["gpu-core", "gpu-hotplug"]),
    "mdev-vgpu": ("Mediated-device vGPU (no hotplug)", ["gpu-core"]),
    "gpu-stress": (
        "GPU lifecycle + stress (pf / vgpu)",
        ["gpu-core", "gpu-hotplug", "hotplug-repeat", "pci-stress"],
    ),
    # Device-specific
    "hugepage": ("Hugepage", ["hugepage_2M_test", "hugepage_1G_test"]),
    "migration": (
        "Live migration",
        [
            "live_migrate_no_device",
            "live_migrate_with_device",
            "live_migrate_ping_pong_with_device",
            "live_migrate_with_device_iperf",
            "cancel_live_migrate_with_device",
            "cancel_and_live_migrate_with_device",
            "live_migrate_after_hotplug_hotunplug_device",
        ],
    ),
    "migration-vgpu": (
        "Live migration (NVIDIA SR-IOV vGPU)",
        [
            "live_migrate_with_device",
            "cancel_live_migrate_with_device",
            "cancel_and_live_migrate_with_device",
            "live_migrate_after_hotplug_hotunplug_device",
        ],
    ),
    "migration-failover": (
        "Live migration (failover VF)",
        [
            "live_migrate_with_failover_vf",
            "live_migrate_after_hotunplug_failover_vf",
            "cancel_live_migrate_with_failover_vf",
            "cancel_and_live_migrate_with_failover_vf",
            "live_migrate_with_two_failover_vfs_one_pf",
            "live_migrate_with_two_failover_vfs_two_pfs",
        ],
    ),
    "failover": (
        "Failover VF",
        [
            "boot_with_failover_vf_test",
            "hotplug_failover_vf_test",
            "hotunplug_failover_vf_test",
            "hotunplug_failover_vf_and_virtio_device_test",
        ],
    ),
    "iommu": (
        "IOMMU",
        [
            "intel_iommu_test",
            "virtio_iommu_test",
            "vfio_inclusive_group_and_intel_iommu_test",
            "vfio_inclusive_group_and_virtio_iommu_test",
        ],
    ),
    "nvme": (
        "NVMe",
        [
            "boot_test",
            "io_test",
            "fio_test",
            "reboot_test",
            "shutdown_test",
            "hotunplug_test",
            "hotplug_and_hotunplug_test",
        ],
    ),
    "intx": (
        "INTx",
        [
            "INTx_test",
            "INTx_boot_test",
            "INTx_reboot_test",
            "INTx_shutdown_test",
            "INTx_hotplug_test",
            "INTx_hotunplug_test",
        ],
    ),
    "multi-pf": (
        "Multi-PF (requires 2+ ports)",
        [
            "boot_multidomain_test",
            "boot_multi_nic_test",
            "hotplug_multi_nic_test",
            "hotunplug_multi_nic_test",
            "suspend_resume_test",
            "intel_iommu_test",
        ],
    ),
}

# Loops that only make sense for one --feature value.
LOOP_FEATURE = {
    "gpu-pf": "pf",
    "vgpu": "vgpu",
    "mdev-vgpu": "mdev_vgpu",
    "migration-vgpu": "vgpu",
    "nvme": "pf",
    "multi-pf": "pf",
}

# Loops that need a device with more than one address in device_addr.
LOOP_MIN_PORTS = {"multi-pf": 2}

# Building blocks: usable inside other loops, but not offered as --test_loop.
INTERNAL_LOOPS = {
    "pci-lifecycle",
    "pci-hotplug",
    "pci-validation",
    "pci-configuration",
    "pci-multifunction",
    "pci-stress",
    "hotplug-repeat",
    "gpu-core",
    "gpu-hotplug",
}

_TEST_NAMES = {name for name, _desc in TEST_LIST}


def resolve_loop(name, seen=()):
    """Expand loop names into the ordered, de-duplicated test list."""
    if name in seen:
        raise ValueError("loop cycle: %s" % " -> ".join(seen + (name,)))
    tests = []
    for item in LOOPS[name][1]:
        found = resolve_loop(item, seen + (name,)) if item in LOOPS else (item,)
        tests += [t for t in found if t not in tests]
    return tests


for _loop in LOOPS:
    for _test in resolve_loop(_loop):
        if _test not in _TEST_NAMES:
            raise ValueError("loop %s: unknown test %s" % (_loop, _test))


def _entry(name):
    constraints = {}
    if name in LOOP_FEATURE:
        constraints["feature"] = LOOP_FEATURE[name]
    if name in LOOP_MIN_PORTS:
        constraints["min_ports"] = LOOP_MIN_PORTS[name]
    return (name, LOOPS[name][0], resolve_loop(name), constraints)


TEST_LOOPS = [_entry(name) for name in LOOPS if name not in INTERNAL_LOOPS]
