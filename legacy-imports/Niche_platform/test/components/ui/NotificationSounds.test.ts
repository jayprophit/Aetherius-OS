import {
  getAllSounds,
  getSoundSettings,
  playNotificationSound,
  previewSound,
  saveSoundSettings,
  setPreferredSound,
  setSoundVolume,
  toggleNotificationSounds,
  type NotificationSoundSettings,
} from '../../../src/components/ui/NotificationSounds';

class MockAudio {
  static instances: MockAudio[] = [];
  src: string;
  volume = 1;
  play = jest.fn().mockResolvedValue(undefined);

  constructor(src: string) {
    this.src = src;
    MockAudio.instances.push(this);
  }
}

beforeEach(() => {
  MockAudio.instances = [];
  localStorage.clear();
  (global as unknown as { Audio: typeof MockAudio }).Audio = MockAudio;
});

describe('NotificationSounds', () => {
  it('returns the documented default settings', () => {
    expect(getSoundSettings()).toEqual({
      enabled: true,
      volume: 0.5,
      preferredSound: 'default',
    });
    expect(Object.keys(getAllSounds())).toHaveLength(8);
    expect(getAllSounds().success.path).toBe('/sounds/success.mp3');
  });

  it('saves, reads, toggles and clamps settings', () => {
    const settings: NotificationSoundSettings = {
      enabled: true,
      volume: 0.25,
      preferredSound: 'mention',
    };
    expect(saveSoundSettings(settings)).toBe(true);
    expect(getSoundSettings()).toEqual(settings);

    expect(toggleNotificationSounds()).toBe(false);
    expect(getSoundSettings().enabled).toBe(false);

    expect(setSoundVolume(4)).toBe(true);
    expect(getSoundSettings().volume).toBe(1);
    expect(setSoundVolume(-1)).toBe(true);
    expect(getSoundSettings().volume).toBe(0);

    expect(setPreferredSound('like')).toBe(true);
    expect(getSoundSettings().preferredSound).toBe('like');
  });

  it('plays the selected sound at the saved volume when enabled', () => {
    saveSoundSettings({ enabled: true, volume: 0.35, preferredSound: 'success' });

    playNotificationSound('success');

    expect(MockAudio.instances).toHaveLength(1);
    expect(MockAudio.instances[0].src).toBe('/sounds/success.mp3');
    expect(MockAudio.instances[0].volume).toBe(0.35);
    expect(MockAudio.instances[0].play).toHaveBeenCalledTimes(1);
  });

  it('does not play when sounds are disabled, but preview ignores the setting', () => {
    saveSoundSettings({ enabled: false, volume: 0.5, preferredSound: 'default' });

    playNotificationSound('message');
    expect(MockAudio.instances).toHaveLength(0);

    previewSound('warning', 0.8);
    expect(MockAudio.instances).toHaveLength(1);
    expect(MockAudio.instances[0].src).toBe('/sounds/warning.mp3');
    expect(MockAudio.instances[0].volume).toBe(0.8);
  });
});
