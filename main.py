class FeatureFlags:
    def __init__(self):
        self.flags = {}

    def add_flag(self, name, value):
        self.flags[name] = value

    def get_flag(self, name):
        return self.flags.get(name)

    def set_flag(self, name, value):
        self.flags[name] = value

    def delete_flag(self, name):
        if name in self.flags:
            del self.flags[name]

    def toggle_flag(self, name):
        if name in self.flags:
            self.flags[name] = not self.flags[name]
        else:
            self.flags[name] = True


class FeatureFlagsManager:
    def __init__(self):
        self.feature_flags = FeatureFlags()

    def enable_feature(self, name):
        self.feature_flags.set_flag(name, True)

    def disable_feature(self, name):
        self.feature_flags.set_flag(name, False)

    def is_feature_enabled(self, name):
        return self.feature_flags.get_flag(name)

    def toggle_feature(self, name):
        self.feature_flags.toggle_flag(name)


class Feature:
    def __init__(self, name):
        self.name = name
        self.manager = FeatureFlagsManager()

    def enable(self):
        self.manager.enable_feature(self.name)

    def disable(self):
        self.manager.disable_feature(self.name)

    def is_enabled(self):
        return self.manager.is_feature_enabled(self.name)

    def toggle(self):
        self.manager.toggle_feature(self.name)


# Misol
feature1 = Feature("feature1")
feature2 = Feature("feature2")

feature1.enable()
print(feature1.is_enabled())  # True
print(feature2.is_enabled())  # False

feature2.toggle()
print(feature2.is_enabled())  # True
print(feature1.is_enabled())  # True

feature1.disable()
print(feature1.is_enabled())  # False
print(feature2.is_enabled())  # True
