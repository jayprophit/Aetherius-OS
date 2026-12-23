type AnalyticsModule = typeof import('../../../src/services/analytics/NotificationAnalyticsService');

let analytics: AnalyticsModule;
let fetchMock: jest.Mock;

beforeEach(() => {
  jest.resetModules();
  jest.isolateModules(() => {
    analytics = require('../../../src/services/analytics/NotificationAnalyticsService');
  });
  fetchMock = jest.fn();
  global.fetch = fetchMock as unknown as typeof fetch;
});

describe('NotificationAnalyticsService', () => {
  it('queues tracked events and syncs them in a batch', async () => {
    fetchMock.mockResolvedValue({ ok: true });

    for (let index = 0; index < 9; index += 1) {
      analytics.trackNotificationEvent({
        type: 'RECEIVED',
        notificationType: 'message',
        id: `notification-${index}`,
      });
    }
    expect(fetchMock).not.toHaveBeenCalled();

    analytics.trackNotificationEvent({ type: 'CLICKED', id: 'notification-9' });
    expect(fetchMock).toHaveBeenCalledTimes(1);

    const [url, init] = fetchMock.mock.calls[0] as [string, RequestInit];
    expect(url).toContain('/analytics/notifications');
    const body = JSON.parse(String(init.body)) as {
      events: { event: { type: string; id: string }; timestamp: string }[];
    };
    expect(body.events).toHaveLength(10);
    expect(body.events[0].event).toEqual({
      type: 'RECEIVED',
      notificationType: 'message',
      id: 'notification-0',
    });
    expect(body.events[9].event).toEqual({ type: 'CLICKED', id: 'notification-9' });
    expect(Number.isNaN(Date.parse(body.events[0].timestamp))).toBe(false);

    // The successful batch was removed from the queue.
    fetchMock.mockClear();
    await expect(analytics.syncEventsToServer()).resolves.toBe(true);
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it('keeps events queued when the server rejects the batch', async () => {
    fetchMock.mockResolvedValue({ ok: false });
    analytics.trackNotificationEvent({ type: 'READ', id: 'notification-1', timeToRead: 4 });

    await expect(analytics.syncEventsToServer()).resolves.toBe(false);

    fetchMock.mockResolvedValue({ ok: true });
    await expect(analytics.syncEventsToServer()).resolves.toBe(true);

    const [, init] = fetchMock.mock.calls[1] as [string, RequestInit];
    const body = JSON.parse(String(init.body)) as { events: { event: { type: string } }[] };
    expect(body.events).toHaveLength(1);
    expect(body.events[0].event.type).toBe('READ');
  });

  it('keeps events queued when the request throws', async () => {
    fetchMock.mockRejectedValue(new Error('network down'));
    analytics.trackNotificationEvent({ type: 'DISMISSED', id: 'notification-2' });

    await expect(analytics.syncEventsToServer()).resolves.toBe(false);

    fetchMock.mockResolvedValue({ ok: true });
    await expect(analytics.syncEventsToServer()).resolves.toBe(true);

    const [, init] = fetchMock.mock.calls[1] as [string, RequestInit];
    const body = JSON.parse(String(init.body)) as { events: { event: { type: string } }[] };
    expect(body.events).toHaveLength(1);
    expect(body.events[0].event.type).toBe('DISMISSED');
  });

  it('does nothing when the queue is empty', async () => {
    await expect(analytics.syncEventsToServer()).resolves.toBe(true);
    expect(fetchMock).not.toHaveBeenCalled();
  });
});
