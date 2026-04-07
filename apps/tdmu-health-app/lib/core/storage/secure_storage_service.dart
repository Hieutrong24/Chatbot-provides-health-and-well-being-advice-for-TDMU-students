class SecureStorageService {
  final Map<String, String> _memory = {};

  Future<void> write({required String key, required String value}) async {
    _memory[key] = value;
  }

  Future<String?> read({required String key}) async => _memory[key];

  Future<void> delete({required String key}) async {
    _memory.remove(key);
  }
}
