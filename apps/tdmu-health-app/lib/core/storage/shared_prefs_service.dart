class SharedPrefsService {
  final Map<String, Object?> _memory = {};

  Future<void> setString(String key, String value) async {
    _memory[key] = value;
  }

  Future<String?> getString(String key) async => _memory[key] as String?;

  Future<void> setBool(String key, bool value) async {
    _memory[key] = value;
  }

  Future<bool?> getBool(String key) async => _memory[key] as bool?;

  Future<void> remove(String key) async {
    _memory.remove(key);
  }
}
