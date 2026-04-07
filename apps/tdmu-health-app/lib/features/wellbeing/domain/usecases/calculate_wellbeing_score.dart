class CalculateWellbeingScore {
  const CalculateWellbeingScore();

  int call(List<int> answers) {
    return answers.fold(0, (sum, item) => sum + item);
  }
}
