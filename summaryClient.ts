export interface SummaryRequest {
  text: string;
}

export interface SummaryResponse {
  summary: string;
  timestamp: string;
  wordCount: number;
}

export async function createSummary(
  baseUrl: string,
  payload: SummaryRequest
): Promise<SummaryResponse> {
  const url = `${baseUrl}/summaries`;
  
  try {
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      const errorText = await response.text().catch(() => 'Unknown error');
      throw new Error(
        `Failed to create summary: ${response.status} ${response.statusText}. ${errorText}`
      );
    }

    const data = await response.json();
    
    const wordCount = data.summary
      ? data.summary.trim().split(/\s+/).filter(word => word.length > 0).length
      : 0;

    return {
      summary: data.summary,
      timestamp: data.timestamp,
      wordCount,
    };
  } catch (error) {
    if (error instanceof Error) {
      throw error;
    }
    throw new Error(`Network error: ${String(error)}`);
  }
}

