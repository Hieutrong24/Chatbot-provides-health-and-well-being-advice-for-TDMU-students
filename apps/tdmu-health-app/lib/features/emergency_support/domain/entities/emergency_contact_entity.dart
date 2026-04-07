class EmergencyContactEntity {
  const EmergencyContactEntity({
    required this.id,
    required this.name,
    required this.description,
    this.phoneNumber,
    this.actionLabel,
    this.available247 = false,
  });

  final String id;
  final String name;
  final String description;
  final String? phoneNumber;
  final String? actionLabel;
  final bool available247;
}
